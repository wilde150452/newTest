#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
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

def read_novel_file(file_path):
    """读取小说文件内容"""
    try:
        # 尝试不同的编码
        encodings = ['utf-8', 'gbk', 'gb2312', 'big5']
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    content = f.read()
                if content and len(content) > 1000:  # 确保内容有效
                    return content
            except UnicodeDecodeError:
                continue
        return None
    except Exception as e:
        print(f"读取文件失败 {file_path}: {e}")
        return None

def split_novel_content(content, novel_title):
    """分割小说内容为章节"""
    chapters = []
    
    # 常见的章节标题模式
    chapter_patterns = [
        r'第[一二三四五六七八九十百千万零0-9]+回.*?\n',
        r'第[一二三四五六七八九十百千万零0-9]+章.*?\n',
        r'第[一二三四五六七八九十百千万零0-9]+节.*?\n',
        r'[一二三四五六七八九十百千万零0-9]+、.*?\n',
        r'Chapter\s*[一二三四五六七八九十百千万零0-9]+.*?\n',
    ]
    
    import re
    
    # 尝试找到章节分割点
    for pattern in chapter_patterns:
        matches = list(re.finditer(pattern, content, re.IGNORECASE))
        if len(matches) > 3:  # 至少要有3个章节才算有效分割
            chapters_data = []
            for i, match in enumerate(matches):
                start = match.start()
                end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
                
                chapter_title = match.group().strip()
                chapter_content = content[start:end].strip()
                
                if len(chapter_content) > 500:  # 确保章节内容足够长
                    chapters_data.append({
                        'title': chapter_title,
                        'content': chapter_content
                    })
            
            if chapters_data:
                return chapters_data
    
    # 如果没有找到合适的章节分割，按段落分割
    paragraphs = content.split('\n\n')
    if len(paragraphs) > 10:
        # 每20段作为一章
        for i in range(0, len(paragraphs), 20):
            chapter_content = '\n\n'.join(paragraphs[i:i+20])
            if chapter_content.strip():
                chapters.append({
                    'title': f'第{i//20 + 1}部分',
                    'content': chapter_content.strip()
                })
    
    # 如果还是没有，整本书作为一章
    if not chapters and content.strip():
        chapters.append({
            'title': '全文',
            'content': content.strip()
        })
    
    return chapters

def import_full_novel_from_file(file_path, author, category=None):
    """从文件导入完整小说"""
    filename = os.path.basename(file_path)
    title = filename.replace('.txt', '').strip()
    
    # 清理标题
    import re
    title = re.sub(r'（.*?）', '', title)
    title = re.sub(r'\(.*?\)', '', title)
    title = re.sub(r'完整版|典藏版|全集|整合版', '', title)
    title = title.strip()
    
    if not title:
        return False
    
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        # 检查小说是否已存在
        cursor.execute("SELECT id FROM novel WHERE title = %s", (title,))
        if cursor.fetchone():
            print(f"小说 {title} 已存在，跳过")
            return False
        
        # 读取文件内容
        content = read_novel_file(file_path)
        if not content:
            print(f"无法读取文件内容: {file_path}")
            return False
        
        # 分割章节
        chapters = split_novel_content(content, title)
        if not chapters:
            print(f"无法分割章节: {title}")
            return False
        
        print(f"正在导入小说: {title}")
        print(f"  - 作者: {author}")
        print(f"  - 章节数: {len(chapters)}")
        print(f"  - 总字数: {len(content)}")
        
        # 插入小说
        intro = content[:200] + "..." if len(content) > 200 else content
        cursor.execute("""
            INSERT INTO novel (title, author, intro, category, read_count) 
            VALUES (%s, %s, %s, %s, %s)
        """, (title, author, intro, category or author, 0))
        
        novel_id = cursor.lastrowid
        
        # 插入章节
        for i, chapter in enumerate(chapters, 1):
            if len(chapter['content']) > 100:  # 只插入有内容的章节
                cursor.execute("""
                    INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                    VALUES (%s, %s, %s, %s)
                """, (novel_id, chapter['title'], chapter['content'], i))
        
        connection.commit()
        print(f"  ✓ 导入成功")
        return True
        
    except Exception as e:
        print(f"导入失败 {title}: {e}")
        if 'connection' in locals():
            connection.rollback()
        return False
    finally:
        if 'connection' in locals():
            connection.close()

def import_all_full_novels():
    """导入所有完整小说"""
    base_path = "武侠小说合集/五大家武侠小说合集"
    
    authors_mapping = {
        '金庸武侠小说全集典藏版/金庸全集TXT': '金庸',
        '古龙武侠小说全集txt完整版': '古龙',
        '梁羽生武侠小说全集整合版': '梁羽生',
        '温瑞安武侠小说全集整合版': '温瑞安',
        '黄易武侠小说全集整合版': '黄易'
    }
    
    total_imported = 0
    
    for author_folder, author_name in authors_mapping.items():
        author_path = os.path.join(base_path, author_folder)
        
        if not os.path.exists(author_path):
            print(f"路径不存在: {author_path}")
            continue
        
        print(f"\n正在导入 {author_name} 的作品...")
        
        # 查找所有txt文件
        txt_files = []
        for root, dirs, files in os.walk(author_path):
            for file in files:
                if file.endswith('.txt') and not file.startswith('目录'):
                    txt_files.append(os.path.join(root, file))
        
        print(f"找到 {len(txt_files)} 个小说文件")
        
        imported_count = 0
        for file_path in txt_files:
            if import_full_novel_from_file(file_path, author_name, author_name):
                imported_count += 1
        
        print(f"{author_name} 作品导入完成，共导入 {imported_count} 本小说")
        total_imported += imported_count
    
    print(f"\n🎉 总共导入了 {total_imported} 本完整武侠小说！")
    
    # 统计信息
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM novel")
        novel_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chapter")
        chapter_count = cursor.fetchone()[0]
        
        print(f"数据库中现有 {novel_count} 本小说，{chapter_count} 个章节")
        
        cursor.close()
        connection.close()
    except Exception as e:
        print(f"统计信息获取失败: {e}")

if __name__ == '__main__':
    import_all_full_novels()
