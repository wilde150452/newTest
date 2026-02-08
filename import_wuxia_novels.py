#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import pymysql
from werkzeug.security import generate_password_hash

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

class NovelImporter:
    def __init__(self):
        self.connection = pymysql.connect(**config)
        self.cursor = self.connection.cursor()
        self.base_path = "武侠小说合集/五大家武侠小说合集"
        
    def __del__(self):
        if hasattr(self, 'connection'):
            self.connection.close()
    
    def clean_filename(self, filename):
        """清理文件名，获取小说标题"""
        # 移除.txt扩展名
        title = filename.replace('.txt', '')
        # 移除常见的版本信息
        title = re.sub(r'（.*?）', '', title)
        title = re.sub(r'\(.*?\)', '', title)
        title = re.sub(r'完整版|典藏版|全集|整合版', '', title)
        return title.strip()
    
    def split_chapters(self, content):
        """将小说内容分割成章节"""
        # 常见的章节分割模式
        patterns = [
            r'第[一二三四五六七八九十百千万零0-9]+回.*?\n',
            r'第[一二三四五六七八九十百千万零0-9]+章.*?\n',
            r'第[一二三四五六七八九十百千万零0-9]+节.*?\n',
            r'第[一二三四五六七八九十百千万零0-9]+卷.*?\n',
            r'[一二三四五六七八九十百千万零0-9]+、.*?\n',
            r'Chapter\s*[一二三四五六七八九十百千万零0-9]+.*?\n',
        ]
        
        chapters = []
        current_chapter = ""
        current_title = ""
        
        for pattern in patterns:
            matches = list(re.finditer(pattern, content, re.IGNORECASE))
            if matches and len(matches) > 5:  # 至少要有5个章节才算有效分割
                for i, match in enumerate(matches):
                    start = match.start()
                    end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
                    
                    if i > 0:
                        chapters.append({
                            'title': current_title,
                            'content': current_chapter.strip()
                        })
                    
                    current_title = match.group().strip()
                    current_chapter = content[start:end]
                
                # 添加最后一个章节
                if current_chapter.strip():
                    chapters.append({
                        'title': current_title,
                        'content': current_chapter.strip()
                    })
                
                return chapters
        
        # 如果没有找到章节分割，按段落分割
        paragraphs = content.split('\n\n')
        if len(paragraphs) > 10:
            for i in range(0, len(paragraphs), 5):  # 每5段作为一个章节
                chapter_content = '\n\n'.join(paragraphs[i:i+5])
                if chapter_content.strip():
                    chapters.append({
                        'title': f'第{i//5 + 1}部分',
                        'content': chapter_content.strip()
                    })
        else:
            # 整本书作为一个章节
            chapters.append({
                'title': '全文',
                'content': content.strip()
            })
        
        return chapters
    
    def import_author_novels(self, author_name, author_path):
        """导入某个作者的所有小说"""
        print(f"\n正在导入 {author_name} 的作品...")
        
        if not os.path.exists(author_path):
            print(f"路径不存在: {author_path}")
            return
        
        # 查找所有txt文件
        txt_files = []
        for root, dirs, files in os.walk(author_path):
            for file in files:
                if file.endswith('.txt') and not file.startswith('目录'):
                    txt_files.append(os.path.join(root, file))
        
        print(f"找到 {len(txt_files)} 个小说文件")
        
        imported_count = 0
        for file_path in txt_files:
            try:
                filename = os.path.basename(file_path)
                title = self.clean_filename(filename)
                
                # 检查是否已存在
                self.cursor.execute("SELECT id FROM novel WHERE title = %s", (title,))
                if self.cursor.fetchone():
                    print(f"跳过已存在的小说: {title}")
                    continue
                
                print(f"正在导入: {title}")
                
                # 读取文件内容
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                # 如果不是utf-8编码，尝试其他编码
                if not content or len(content) < 100:
                    try:
                        with open(file_path, 'r', encoding='gbk', errors='ignore') as f:
                            content = f.read()
                    except:
                        try:
                            with open(file_path, 'r', encoding='gb2312', errors='ignore') as f:
                                content = f.read()
                        except:
                            print(f"无法读取文件: {filename}")
                            continue
                
                if not content or len(content) < 1000:
                    print(f"文件内容太少，跳过: {filename}")
                    continue
                
                # 插入小说
                intro = content[:200] + "..." if len(content) > 200 else content
                self.cursor.execute("""
                    INSERT INTO novel (title, author, intro, category, read_count) 
                    VALUES (%s, %s, %s, %s, %s)
                """, (title, author_name, intro, author_name, 0))
                
                novel_id = self.cursor.lastrowid
                
                # 分割章节
                chapters = self.split_chapters(content)
                print(f"  分割出 {len(chapters)} 个章节")
                
                # 插入章节
                for i, chapter in enumerate(chapters, 1):
                    if len(chapter['content']) > 100:  # 只插入有内容的章节
                        self.cursor.execute("""
                            INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                            VALUES (%s, %s, %s, %s)
                        """, (novel_id, chapter['title'], chapter['content'], i))
                
                self.connection.commit()
                imported_count += 1
                print(f"  ✓ 导入成功")
                
            except Exception as e:
                print(f"导入失败 {filename}: {e}")
                self.connection.rollback()
        
        print(f"{author_name} 作品导入完成，共导入 {imported_count} 本小说")
        return imported_count
    
    def import_all_novels(self):
        """导入所有武侠小说"""
        authors = {
            '金庸': '金庸武侠小说全集典藏版/金庸全集TXT',
            '古龙': '古龙武侠小说全集txt完整版',
            '梁羽生': '梁羽生武侠小说全集整合版',
            '温瑞安': '温瑞安武侠小说全集整合版',
            '黄易': '黄易武侠小说全集整合版'
        }
        
        total_imported = 0
        
        for author, subfolder in authors.items():
            author_path = os.path.join(self.base_path, subfolder)
            count = self.import_author_novels(author, author_path)
            total_imported += count
        
        print(f"\n🎉 导入完成！总共导入了 {total_imported} 本武侠小说")
        
        # 统计信息
        self.cursor.execute("SELECT COUNT(*) FROM novel")
        novel_count = self.cursor.fetchone()[0]
        
        self.cursor.execute("SELECT COUNT(*) FROM chapter")
        chapter_count = self.cursor.fetchone()[0]
        
        print(f"数据库中现有 {novel_count} 本小说，{chapter_count} 个章节")

def main():
    importer = NovelImporter()
    importer.import_all_novels()

if __name__ == '__main__':
    main()
