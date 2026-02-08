#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import pymysql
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
    """智能章节分割"""
    chapters = []
    
    # 章节标题模式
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
        if len(matches) >= 3:
            chapters_data = []
            for i, match in enumerate(matches):
                start = match.start()
                end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
                
                chapter_title = match.group().strip()
                chapter_content = content[start:end].strip()
                
                # 清理章节标题
                chapter_title = re.sub(r'[=\-\s]+', '', chapter_title)
                chapter_title = chapter_title[:50]
                
                if len(chapter_content) > 200:
                    chapters_data.append({
                        'title': chapter_title,
                        'content': chapter_content
                    })
            
            if chapters_data:
                return chapters_data
    
    # 按段落分割
    paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
    if len(paragraphs) > 20:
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
            return chapters
    
    # 整本书作为一章
    if content.strip():
        chapters.append({
            'title': '全文',
            'content': content.strip()
        })
    
    return chapters

def restore_deleted_novels():
    """恢复误删的小说"""
    base_path = "武侠小说合集/五大家武侠小说合集"
    
    # 要恢复的小说列表
    novels_to_restore = [
        {
            'file': '温瑞安武侠小说全集整合版/温瑞安武侠小说全集39部/01剑气长江.txt',
            'title': '剑气长江',
            'author': '温瑞安',
            'category': '温瑞安'
        },
        {
            'file': '温瑞安武侠小说全集整合版/温瑞安武侠小说全集39部/02江山如画.txt',
            'title': '江山如画',
            'author': '温瑞安',
            'category': '温瑞安'
        },
        {
            'file': '温瑞安武侠小说全集整合版/温瑞安武侠小说全集39部/03两广豪杰.txt',
            'title': '两广豪杰',
            'author': '温瑞安',
            'category': '温瑞安'
        },
        {
            'file': '温瑞安武侠小说全集整合版/温瑞安武侠小说全集39部/01温柔一刀.txt',
            'title': '温柔一刀',
            'author': '温瑞安',
            'category': '温瑞安'
        },
        {
            'file': '温瑞安武侠小说全集整合版/温瑞安武侠小说全集39部/02一怒拔剑.txt',
            'title': '一怒拔剑',
            'author': '温瑞安',
            'category': '温瑞安'
        },
        {
            'file': '温瑞安武侠小说全集整合版/温瑞安武侠小说全集39部/03惊艳一枪.txt',
            'title': '惊艳一枪',
            'author': '温瑞安',
            'category': '温瑞安'
        }
    ]
    
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        print("🔄 正在恢复误删的小说...")
        restored_count = 0
        
        for novel_info in novels_to_restore:
            file_path = os.path.join(base_path, novel_info['file'])
            
            if not os.path.exists(file_path):
                print(f"  ❌ 文件不存在: {file_path}")
                continue
            
            # 检查是否已存在
            cursor.execute("SELECT id FROM novel WHERE title = %s", (novel_info['title'],))
            if cursor.fetchone():
                print(f"  ⏭️ 跳过（已存在）：{novel_info['title']}")
                continue
            
            # 读取文件内容
            content = read_novel_file(file_path)
            if not content:
                print(f"  ❌ 无法读取：{novel_info['title']}")
                continue
            
            print(f"  📖 正在恢复：{novel_info['title']}")
            
            # 分割章节
            chapters = smart_chapter_split(content, novel_info['title'])
            if not chapters:
                print(f"  ❌ 无法分割章节：{novel_info['title']}")
                continue
            
            # 插入小说
            intro = content[:400] + "..." if len(content) > 400 else content
            cursor.execute("""
                INSERT INTO novel (title, author, intro, category, read_count) 
                VALUES (%s, %s, %s, %s, %s)
            """, (novel_info['title'], novel_info['author'], intro, novel_info['category'], 0))
            
            novel_id = cursor.lastrowid
            
            # 插入章节
            imported_chapters = 0
            for i, chapter in enumerate(chapters, 1):
                if len(chapter['content']) > 100:
                    cursor.execute("""
                        INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                        VALUES (%s, %s, %s, %s)
                    """, (novel_id, chapter['title'], chapter['content'], i))
                    imported_chapters += 1
            
            print(f"    ✓ 恢复成功，共 {imported_chapters} 章")
            restored_count += 1
        
        connection.commit()
        print(f"✅ 共恢复 {restored_count} 本小说")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"恢复失败: {e}")

def merge_four_classics():
    """合并四大名著"""
    base_path = "四大名著TXT全集精美电子书"
    
    # 四大名著配置
    classics = [
        {
            'folder': '三国演义全集txt',
            'author': '罗贯中',
            'category': '古典名著',
            'title': '三国演义'
        },
        {
            'folder': '水浒传全集txt',
            'author': '施耐庵',
            'category': '古典名著',
            'title': '水浒传'
        },
        {
            'folder': '红楼梦全集txt',
            'author': '曹雪芹',
            'category': '古典名著',
            'title': '红楼梦'
        },
        {
            'folder': '西游记全集txt',
            'author': '吴承恩',
            'category': '古典名著',
            'title': '西游记'
        }
    ]
    
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        print("\n🔄 正在合并四大名著...")
        merged_count = 0
        
        for classic in classics:
            classic_path = os.path.join(base_path, classic['folder'])
            
            if not os.path.exists(classic_path):
                print(f"  ❌ 路径不存在: {classic_path}")
                continue
            
            print(f"  📖 正在合并：{classic['title']}")
            
            # 查找所有txt文件
            txt_files = []
            for file in os.listdir(classic_path):
                if file.lower().endswith('.txt'):
                    txt_files.append(os.path.join(classic_path, file))
            
            # 按文件名排序
            txt_files.sort()
            
            # 合并所有文件内容
            all_content = ""
            for file_path in txt_files:
                content = read_novel_file(file_path)
                if content:
                    all_content += content + "\n\n"
            
            if not all_content:
                print(f"  ❌ 无法读取内容：{classic['title']}")
                continue
            
            # 删除已存在的分卷版本
            titles_to_delete = [f"{classic['title']} {i:02d}" for i in range(1, 10)]
            for title in titles_to_delete:
                cursor.execute("SELECT id FROM novel WHERE title = %s", (title,))
                result = cursor.fetchone()
                if result:
                    novel_id = result[0]
                    cursor.execute("DELETE FROM chapter WHERE novel_id = %s", (novel_id,))
                    cursor.execute("DELETE FROM read_record WHERE novel_id = %s", (novel_id,))
                    cursor.execute("DELETE FROM collection WHERE novel_id = %s", (novel_id,))
                    cursor.execute("DELETE FROM novel WHERE id = %s", (novel_id,))
                    print(f"    🗑️ 删除分卷：{title}")
            
            # 分割章节
            chapters = smart_chapter_split(all_content, classic['title'])
            if not chapters:
                print(f"  ❌ 无法分割章节：{classic['title']}")
                continue
            
            # 插入合并后的小说
            intro = all_content[:400] + "..." if len(all_content) > 400 else all_content
            cursor.execute("""
                INSERT INTO novel (title, author, intro, category, read_count) 
                VALUES (%s, %s, %s, %s, %s)
            """, (classic['title'], classic['author'], intro, classic['category'], 0))
            
            novel_id = cursor.lastrowid
            
            # 插入章节
            imported_chapters = 0
            for i, chapter in enumerate(chapters, 1):
                if len(chapter['content']) > 100:
                    cursor.execute("""
                        INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                        VALUES (%s, %s, %s, %s)
                    """, (novel_id, chapter['title'], chapter['content'], i))
                    imported_chapters += 1
            
            print(f"    ✓ 合并成功，共 {imported_chapters} 章")
            merged_count += 1
        
        connection.commit()
        print(f"\n✅ 四大名著合并完成！共合并 {merged_count} 本小说")
        
        # 统计信息
        cursor.execute("SELECT COUNT(*) FROM novel")
        novel_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chapter")
        chapter_count = cursor.fetchone()[0]
        
        print(f"📊 数据库统计：{novel_count} 本小说，{chapter_count} 个章节")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"合并失败: {e}")

def main():
    """主函数"""
    print("🚀 开始恢复和合并操作...")
    
    # 恢复误删的小说
    restore_deleted_novels()
    
    # 合并四大名著
    merge_four_classics()
    
    print("\n✅ 恢复和合并操作完成！")

if __name__ == '__main__':
    main()
