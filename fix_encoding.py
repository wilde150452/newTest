#!/usr/bin/env python3
# -*- coding: utf-8 -*-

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

def clean_chinese_text(text):
    """清理中文乱码文本"""
    if not text:
        return text
    
    # 移除明显的乱码字符
    # 使用正则表达式只保留中文字符、数字、标点符号
    cleaned = re.sub(r'[^\u4e00-\u9fff\u3400-\u4dbf\w\u4e00-\u9fff\uf900-\ufaff\u3040-\u309f\u30a0-\u30ff\uff00-\uffef\s\.,!?;:，。！？；：""''''()（）【】《》\n\r]', '', text)
    
    return cleaned.strip()

def fix_database_encoding():
    """修复数据库编码问题"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        print("正在修复数据库编码问题...")
        
        # 获取所有小说
        cursor.execute("SELECT id, title, author, intro FROM novel")
        novels = cursor.fetchall()
        
        for novel in novels:
            novel_id, title, author, intro = novel
            
            # 清理标题
            clean_title = clean_chinese_text(title)
            if clean_title != title:
                print(f"修复小说标题: {title} -> {clean_title}")
                cursor.execute("UPDATE novel SET title = %s WHERE id = %s", (clean_title, novel_id))
            
            # 清理作者
            clean_author = clean_chinese_text(author)
            if clean_author != author:
                print(f"修复作者: {author} -> {clean_author}")
                cursor.execute("UPDATE novel SET author = %s WHERE id = %s", (clean_author, novel_id))
            
            # 清理简介
            clean_intro = clean_chinese_text(intro)
            if clean_intro != intro:
                print(f"修复简介: {intro[:50]}... -> {clean_intro[:50]}...")
                cursor.execute("UPDATE novel SET intro = %s WHERE id = %s", (clean_intro, novel_id))
        
        # 获取所有章节
        cursor.execute("SELECT id, chapter_name, content FROM chapter")
        chapters = cursor.fetchall()
        
        for chapter in chapters:
            chapter_id, chapter_name, content = chapter
            
            # 清理章节标题
            clean_chapter_name = clean_chinese_text(chapter_name)
            if clean_chapter_name != chapter_name:
                print(f"修复章节标题: {chapter_name} -> {clean_chapter_name}")
                cursor.execute("UPDATE chapter SET chapter_name = %s WHERE id = %s", (clean_chapter_name, chapter_id))
            
            # 清理章节内容
            clean_content = clean_chinese_text(content)
            if clean_content != content:
                print(f"修复章节内容: {chapter_name} - 长度: {len(content)} -> {len(clean_content)}")
                cursor.execute("UPDATE chapter SET content = %s WHERE id = %s", (clean_content, chapter_id))
        
        connection.commit()
        print("数据库编码修复完成！")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"修复过程中出错: {e}")

if __name__ == '__main__':
    fix_database_encoding()
