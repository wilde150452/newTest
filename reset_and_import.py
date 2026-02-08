#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

def reset_database():
    """重置数据库，清空所有小说和章节"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        print("正在重置数据库...")
        
        # 禁用外键检查
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # 清空所有数据
        cursor.execute("DELETE FROM chapter")
        cursor.execute("DELETE FROM novel")
        cursor.execute("DELETE FROM read_record")
        cursor.execute("DELETE FROM collection")
        
        # 重新启用外键检查
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        connection.commit()
        print("数据库重置完成！")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"重置数据库失败: {e}")

if __name__ == '__main__':
    reset_database()
    print("现在可以运行 import_full_novels.py 来导入完整小说")
