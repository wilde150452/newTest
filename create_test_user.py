#!/usr/bin/env python3
# -*- coding: utf-8 -*-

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

def create_test_user():
    """创建测试用户"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        # 检查是否已存在
        cursor.execute("SELECT id FROM user WHERE username = %s", ('testuser',))
        if cursor.fetchone():
            print("测试用户已存在")
            return
        
        # 创建测试用户
        password_hash = generate_password_hash('test123')
        cursor.execute("""
            INSERT INTO user (username, password, is_admin, is_active) 
            VALUES (%s, %s, %s, %s)
        """, ('testuser', password_hash, False, True))
        
        connection.commit()
        print("✅ 测试用户创建成功")
        print("用户名: testuser")
        print("密码: test123")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"创建用户失败: {e}")

if __name__ == '__main__':
    create_test_user()
