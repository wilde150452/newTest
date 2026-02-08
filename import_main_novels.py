#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import pymysql
from werkzeug.security import generate_password_hash
import re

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

def import_specific_novels():
    """导入特定的几本主要小说"""
    # 要导入的小说列表
    novels_to_import = [
        {
            'file': '武侠小说合集/五大家武侠小说合集/金庸武侠小说全集典藏版/金庸全集TXT/神雕侠侣.txt',
            'title': '神雕侠侣',
            'author': '金庸',
            'category': '金庸'
        },
        {
            'file': '武侠小说合集/五大家武侠小说合集/金庸武侠小说全集典藏版/金庸全集TXT/射雕英雄传.txt',
            'title': '射雕英雄传',
            'author': '金庸',
            'category': '金庸'
        },
        {
            'file': '武侠小说合集/五大家武侠小说合集/金庸武侠小说全集典藏版/金庸全集TXT/倚天屠龙记.txt',
            'title': '倚天屠龙记',
            'author': '金庸',
            'category': '金庸'
        },
        {
            'file': '武侠小说合集/五大家武侠小说合集/古龙武侠小说全集txt完整版/多情剑客无情剑.txt',
            'title': '多情剑客无情剑',
            'author': '古龙',
            'category': '古龙'
        },
        {
            'file': '武侠小说合集/五大家武侠小说合集/古龙武侠小说全集txt完整版/绝代双骄.txt',
            'title': '绝代双骄',
            'author': '古龙',
            'category': '古龙'
        }
    ]
    
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        total_imported = 0
        
        for novel_info in novels_to_import:
            file_path = novel_info['file']
            title = novel_info['title']
            author = novel_info['author']
            category = novel_info['category']
            
            if not os.path.exists(file_path):
                print(f"文件不存在: {file_path}")
                continue
            
            # 检查小说是否已存在
            cursor.execute("SELECT id FROM novel WHERE title = %s", (title,))
            if cursor.fetchone():
                print(f"小说 {title} 已存在，跳过")
                continue
            
            print(f"正在导入: {title}")
            
            # 读取文件内容
            content = read_novel_file(file_path)
            if not content:
                print(f"无法读取文件内容: {file_path}")
                continue
            
            # 分割章节
            chapters = split_novel_content(content, title)
            if not chapters:
                print(f"无法分割章节: {title}")
                continue
            
            print(f"  - 章节数: {len(chapters)}")
            print(f"  - 总字数: {len(content)}")
            
            # 插入小说
            intro = content[:300] + "..." if len(content) > 300 else content
            cursor.execute("""
                INSERT INTO novel (title, author, intro, category, read_count) 
                VALUES (%s, %s, %s, %s, %s)
            """, (title, author, intro, category, 0))
            
            novel_id = cursor.lastrowid
            
            # 插入章节
            imported_chapters = 0
            for i, chapter in enumerate(chapters, 1):
                if len(chapter['content']) > 100:  # 只插入有内容的章节
                    cursor.execute("""
                        INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                        VALUES (%s, %s, %s, %s)
                    """, (novel_id, chapter['title'], chapter['content'], i))
                    imported_chapters += 1
            
            connection.commit()
            print(f"  ✓ 导入成功，共 {imported_chapters} 章")
            total_imported += 1
        
        print(f"\n🎉 总共导入了 {total_imported} 本完整武侠小说！")
        
        # 统计信息
        cursor.execute("SELECT COUNT(*) FROM novel")
        novel_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chapter")
        chapter_count = cursor.fetchone()[0]
        
        print(f"数据库中现有 {novel_count} 本小说，{chapter_count} 个章节")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"导入失败: {e}")
        if 'connection' in locals():
            connection.rollback()

if __name__ == '__main__':
    import_specific_novels()
