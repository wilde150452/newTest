#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql
import os

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': input("请输入MySQL root密码: "),
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

try:
    # 连接数据库
    connection = pymysql.connect(**config)
    cursor = connection.cursor()
    
    # 读取SQL文件
    with open('database_schema.sql', 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # 分割SQL语句
    sql_statements = sql_content.split(';')
    
    # 执行SQL语句
    for statement in sql_statements:
        statement = statement.strip()
        if statement and not statement.startswith('--'):
            try:
                cursor.execute(statement)
                connection.commit()
            except pymysql.Error as e:
                print(f"执行SQL语句时出错: {e}")
                print(f"SQL语句: {statement[:100]}...")
                connection.rollback()
    
    print("数据库导入成功！")
    
    # 检查表是否创建成功
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print(f"成功创建 {len(tables)} 个表:")
    for table in tables:
        print(f"  - {table[0]}")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"导入数据库时出错: {e}")
