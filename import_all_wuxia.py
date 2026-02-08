#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import pymysql
import re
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
    """读取小说文件内容，支持多种编码"""
    try:
        encodings = ['utf-8', 'gbk', 'gb2312', 'big5', 'ansi']
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    content = f.read()
                if content and len(content) > 1000:
                    return content
            except UnicodeDecodeError:
                continue
        return None
    except Exception as e:
        print(f"读取文件失败 {file_path}: {e}")
        return None

def smart_chapter_split(content, novel_title):
    """智能章节分割，多种策略"""
    chapters = []
    
    # 策略1：标准章节标题
    chapter_patterns = [
        r'第[一二三四五六七八九十百千万零0-9]+回[^\n]*\n',
        r'第[一二三四五六七八九十百千万零0-9]+章[^\n]*\n',
        r'第[一二三四五六七八九十百千万零0-9]+节[^\n]*\n',
        r'第[一二三四五六七八九十百千万零0-9]+集[^\n]*\n',
        r'[一二三四五六七八九十百千万零0-9]+、[^\n]*\n',
        r'[一二三四五六七八九十百千万零0-9]+\s*[、\.][^\n]*\n',
        r'Chapter\s*[一二三四五六七八九十百千万零0-9]+[^\n]*\n',
        r'第[0-9]+回[^\n]*\n',
        r'第[0-9]+章[^\n]*\n',
        r'第[0-9]+节[^\n]*\n',
        r'楔子[^\n]*\n',
        r'引子[^\n]*\n',
        r'序[^\n]*\n',
        r'前言[^\n]*\n',
        r'后记[^\n]*\n',
        r'尾声[^\n]*\n'
    ]
    
    # 尝试每种模式
    for pattern in chapter_patterns:
        matches = list(re.finditer(pattern, content, re.IGNORECASE | re.MULTILINE))
        if len(matches) >= 3:  # 至少3个章节才认为有效
            chapters_data = []
            for i, match in enumerate(matches):
                start = match.start()
                end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
                
                chapter_title = match.group().strip()
                chapter_content = content[start:end].strip()
                
                # 清理章节标题
                chapter_title = re.sub(r'[=\-\s]+', '', chapter_title)
                chapter_title = chapter_title[:50]  # 限制长度
                
                if len(chapter_content) > 200:  # 确保内容足够长
                    chapters_data.append({
                        'title': chapter_title,
                        'content': chapter_content
                    })
            
            if chapters_data:
                print(f"  使用模式匹配分割，找到 {len(chapters_data)} 章")
                return chapters_data
    
    # 策略2：按数字分割
    number_pattern = r'(?:^|\n)\s*[第0-9一二三四五六七八九十百千万零]+\s*[章回节集]\s*[^\n]*\n'
    matches = list(re.finditer(number_pattern, content, re.IGNORECASE | re.MULTILINE))
    if len(matches) >= 3:
        chapters_data = []
        for i, match in enumerate(matches):
            start = match.start()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
            
            chapter_title = match.group().strip()
            chapter_content = content[start:end].strip()
            chapter_title = re.sub(r'[=\-\s]+', '', chapter_title)
            chapter_title = chapter_title[:50]
            
            if len(chapter_content) > 200:
                chapters_data.append({
                    'title': chapter_title,
                    'content': chapter_content
                })
        
        if chapters_data:
            print(f"  使用数字模式分割，找到 {len(chapters_data)} 章")
            return chapters_data
    
    # 策略3：按段落分割（适用于没有明确章节的小说）
    paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
    if len(paragraphs) > 20:
        print(f"  按段落分割，共 {len(paragraphs)} 段")
        
        # 每15-20段作为一章
        chapter_size = 15
        for i in range(0, len(paragraphs), chapter_size):
            chapter_paragraphs = paragraphs[i:i + chapter_size]
            chapter_content = '\n\n'.join(chapter_paragraphs)
            
            if chapter_content:
                chapters.append({
                    'title': f'第{i//chapter_size + 1}部分',
                    'content': chapter_content
                })
        
        if chapters:
            print(f"  按段落分割完成，共 {len(chapters)} 章")
            return chapters
    
    # 策略4：整本书作为一章
    if content.strip():
        print("  无法分割章节，整本书作为一章")
        chapters.append({
            'title': '全文',
            'content': content.strip()
        })
    
    return chapters

def clean_novel_title(filename):
    """清理小说标题"""
    import re
    title = filename.replace('.txt', '').replace('.TXT', '')
    
    # 移除常见的后缀
    title = re.sub(r'（.*?）', '', title)
    title = re.sub(r'\(.*?\)', '', title)
    title = re.sub(r'完整版|典藏版|全集|整合版|精校版|校对版', '', title)
    title = re.sub(r'金庸|古龙|梁羽生|温瑞安|黄易', '', title)
    title = title.strip()
    
    return title if title else "未知小说"

def get_all_wuxia_files():
    """获取所有武侠小说文件"""
    base_path = "武侠小说合集/五大家武侠小说合集"
    authors_mapping = {
        '金庸武侠小说全集典藏版/金庸全集TXT': '金庸',
        '古龙武侠小说全集txt完整版': '古龙',
        '梁羽生武侠小说全集整合版/梁羽生武侠小说全集39部': '梁羽生',
        '温瑞安武侠小说全集整合版': '温瑞安',
        '黄易武侠小说全集整合版': '黄易'
    }
    
    all_files = []
    
    for author_folder, author_name in authors_mapping.items():
        author_path = os.path.join(base_path, author_folder)
        
        if not os.path.exists(author_path):
            print(f"路径不存在: {author_path}")
            continue
        
        print(f"\n正在扫描 {author_name} 的作品...")
        
        # 查找所有txt文件
        for root, dirs, files in os.walk(author_path):
            for file in files:
                if file.lower().endswith('.txt') and not file.lower().startswith('目录'):
                    file_path = os.path.join(root, file)
                    title = clean_novel_title(file)
                    
                    all_files.append({
                        'path': file_path,
                        'title': title,
                        'author': author_name,
                        'category': author_name,
                        'filename': file
                    })
    
    return all_files

def import_all_novels():
    """导入所有武侠小说"""
    print("🚀 开始导入五大家武侠小说全集...")
    
    # 重置数据库
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        print("正在清空现有数据...")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        cursor.execute("DELETE FROM chapter")
        cursor.execute("DELETE FROM novel")
        cursor.execute("DELETE FROM read_record")
        cursor.execute("DELETE FROM collection")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        connection.commit()
        print("✓ 数据库清空完成")
        
    except Exception as e:
        print(f"清空数据库失败: {e}")
        return
    
    # 获取所有小说文件
    all_files = get_all_wuxia_files()
    print(f"\n📚 找到 {len(all_files)} 本小说文件")
    
    # 导入统计
    success_count = 0
    fail_count = 0
    total_chapters = 0
    
    for i, file_info in enumerate(all_files, 1):
        print(f"\n[{i}/{len(all_files)}] 正在导入: {file_info['title']}")
        print(f"  作者: {file_info['author']}")
        print(f"  文件: {file_info['filename']}")
        
        try:
            # 读取文件内容
            content = read_novel_file(file_info['path'])
            if not content:
                print(f"  ❌ 无法读取文件内容")
                fail_count += 1
                continue
            
            print(f"  📄 文件大小: {len(content)} 字符")
            
            # 智能分割章节
            chapters = smart_chapter_split(content, file_info['title'])
            if not chapters:
                print(f"  ❌ 无法分割章节")
                fail_count += 1
                continue
            
            print(f"  📖 章节数: {len(chapters)}")
            
            # 插入小说
            intro = content[:400] + "..." if len(content) > 400 else content
            cursor.execute("""
                INSERT INTO novel (title, author, intro, category, read_count) 
                VALUES (%s, %s, %s, %s, %s)
            """, (file_info['title'], file_info['author'], intro, file_info['category'], 0))
            
            novel_id = cursor.lastrowid
            
            # 插入章节
            imported_chapters = 0
            for j, chapter in enumerate(chapters, 1):
                if len(chapter['content']) > 100:
                    cursor.execute("""
                        INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                        VALUES (%s, %s, %s, %s)
                    """, (novel_id, chapter['title'], chapter['content'], j))
                    imported_chapters += 1
            
            connection.commit()
            print(f"  ✅ 导入成功，共 {imported_chapters} 章")
            success_count += 1
            total_chapters += imported_chapters
            
        except Exception as e:
            print(f"  ❌ 导入失败: {e}")
            fail_count += 1
            if 'connection' in locals():
                connection.rollback()
    
    # 最终统计
    print(f"\n🎉 导入完成！")
    print(f"✅ 成功导入: {success_count} 本小说")
    print(f"❌ 导入失败: {fail_count} 本小说")
    print(f"📖 总章节数: {total_chapters}")
    
    # 数据库统计
    try:
        cursor.execute("SELECT COUNT(*) FROM novel")
        novel_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chapter")
        chapter_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT author, COUNT(*) as count FROM novel GROUP BY author ORDER BY count DESC")
        author_stats = cursor.fetchall()
        
        print(f"\n📊 数据库统计:")
        print(f"  小说总数: {novel_count}")
        print(f"  章节总数: {chapter_count}")
        print(f"  作者分布:")
        for author, count in author_stats:
            print(f"    {author}: {count} 本")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"统计信息获取失败: {e}")

if __name__ == '__main__':
    import_all_novels()
