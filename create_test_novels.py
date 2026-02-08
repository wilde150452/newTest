#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql
import random

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

def create_test_novels():
    """创建测试小说数据来触发分页"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        # 检查当前小说数量
        cursor.execute("SELECT COUNT(*) FROM novel")
        current_count = cursor.fetchone()[0]
        
        print(f"当前小说数量: {current_count}")
        
        # 如果小说数量少于25，创建一些测试数据
        if current_count < 25:
            print("正在创建测试小说数据...")
            
            test_novels = [
                ("测试小说一", "测试作者A", "测试分类", "这是第一本测试小说的简介"),
                ("测试小说二", "测试作者B", "测试分类", "这是第二本测试小说的简介"),
                ("测试小说三", "测试作者C", "测试分类", "这是第三本测试小说的简介"),
                ("测试小说四", "测试作者D", "测试分类", "这是第四本测试小说的简介"),
                ("测试小说五", "测试作者E", "测试分类", "这是第五本测试小说的简介"),
                ("测试小说六", "测试作者F", "测试分类", "这是第六本测试小说的简介"),
                ("测试小说七", "测试作者G", "测试分类", "这是第七本测试小说的简介"),
                ("测试小说八", "测试作者H", "测试分类", "这是第八本测试小说的简介"),
                ("测试小说九", "测试作者I", "测试分类", "这是第九本测试小说的简介"),
                ("测试小说十", "测试作者J", "测试分类", "这是第十本测试小说的简介"),
            ]
            
            for title, author, category, intro in test_novels:
                # 检查是否已存在
                cursor.execute("SELECT id FROM novel WHERE title = %s", (title,))
                if cursor.fetchone():
                    continue
                
                # 插入小说
                cursor.execute("""
                    INSERT INTO novel (title, author, intro, category, read_count) 
                    VALUES (%s, %s, %s, %s, %s)
                """, (title, author, intro, category, random.randint(0, 1000)))
                
                # 获取小说ID
                novel_id = cursor.lastrowid
                
                # 为每本小说添加一些测试章节
                for i in range(1, 4):
                    cursor.execute("""
                        INSERT INTO chapter (novel_id, chapter_name, content, order_num) 
                        VALUES (%s, %s, %s, %s)
                    """, (novel_id, f"第{i}章", f"这是{title}的第{i}章内容...", i))
            
            connection.commit()
            print(f"✅ 成功创建 {len(test_novels)} 本测试小说")
        
        # 检查最终数量
        cursor.execute("SELECT COUNT(*) FROM novel")
        final_count = cursor.fetchone()[0]
        print(f"最终小说数量: {final_count}")
        
        if final_count > 20:
            print("✅ 小说数量超过20本，分页应该会显示")
        else:
            print("ℹ️ 小说数量不足，分页不会显示")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"创建测试数据失败: {e}")

if __name__ == '__main__':
    create_test_novels()
