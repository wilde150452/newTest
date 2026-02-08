#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pymysql
from flask_sqlalchemy import Pagination

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'xyk150452',
    'database': 'wuxia_novel_platform',
    'charset': 'utf8mb4'
}

def test_pagination_object():
    """测试分页对象"""
    try:
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        
        # 获取总数量
        cursor.execute("SELECT COUNT(*) FROM novel")
        total = cursor.fetchone()[0]
        
        print(f"小说总数: {total}")
        
        # 模拟分页对象
        page = 1
        per_page = 20
        
        # 计算分页信息
        total_pages = (total + per_page - 1) // per_page
        has_prev = page > 1
        has_next = page < total_pages
        
        print(f"分页信息:")
        print(f"  当前页: {page}")
        print(f"  每页: {per_page}")
        print(f"  总页数: {total_pages}")
        print(f"  有上一页: {has_prev}")
        print(f"  有下一页: {has_next}")
        print(f"  是否显示分页: {total_pages > 1}")
        
        # 测试Flask-SQLAlchemy的Pagination对象
        from app import create_app, db
        app = create_app()
        
        with app.app_context():
            # 创建查询
            query = db.session.execute(db.select(db.text("SELECT * FROM novel ORDER BY create_time DESC")))
            
            # 创建分页对象
            pagination = Pagination(query=query, page=page, per_page=per_page)
            
            print(f"\nFlask-SQLAlchemy Pagination对象:")
            print(f"  pages: {pagination.pages}")
            print(f"  has_prev: {pagination.has_prev}")
            print(f"  has_next: {pagination.has_next}")
            print(f"  iter_pages: {list(pagination.iter_pages())}")
            print(f"  total: {pagination.total}")
            print(f"  items: {len(pagination.items)}")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_pagination_object()
