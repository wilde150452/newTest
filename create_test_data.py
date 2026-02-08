#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql
from datetime import datetime, timedelta

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

def create_test_data():
    """创建测试数据"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        # 获取测试用户ID
        cursor.execute("SELECT id FROM user WHERE username = %s", ('testuser',))
        user_result = cursor.fetchone()
        if not user_result:
            print("测试用户不存在")
            return
        
        user_id = user_result[0]
        
        # 获取小说ID
        cursor.execute("SELECT id, title FROM novel LIMIT 3")
        novels = cursor.fetchall()
        
        if len(novels) < 3:
            print("小说数据不足")
            return
        
        # 创建阅读记录
        print("正在创建阅读记录...")
        for i, (novel_id, title) in enumerate(novels):
            # 获取该小说的第一章
            cursor.execute("SELECT id, chapter_name FROM chapter WHERE novel_id = %s ORDER BY order_num LIMIT 1", (novel_id,))
            chapter_result = cursor.fetchone()
            
            if chapter_result:
                chapter_id, chapter_name = chapter_result[0], chapter_result[1]
                
                # 插入阅读记录
                read_time = datetime.now() - timedelta(hours=i*2)
                cursor.execute("""
                    INSERT INTO read_record (user_id, novel_id, chapter_id, read_time) 
                    VALUES (%s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE read_time = VALUES(read_time)
                """, (user_id, novel_id, chapter_id, read_time))
                
                print(f"  - {title}: {chapter_name}")
        
        # 创建收藏记录
        print("正在创建收藏记录...")
        for i, (novel_id, title) in enumerate(novels[:2]):
            collect_time = datetime.now() - timedelta(hours=i*3)
            cursor.execute("""
                INSERT INTO collection (user_id, novel_id, collect_time) 
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE collect_time = VALUES(collect_time)
            """, (user_id, novel_id, collect_time))
            
            print(f"  - {title}")
        
        connection.commit()
        print("✅ 测试数据创建成功！")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"创建测试数据失败: {e}")

if __name__ == '__main__':
    create_test_data()
