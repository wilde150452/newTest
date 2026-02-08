#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_edit_functions():
    """测试编辑功能"""
    base_url = "http://localhost:5000"
    
    # 首先登录获取session
    session = requests.Session()
    
    # 登录
    login_data = {
        'username': 'admin',
        'password': 'admin123'
    }
    
    try:
        login_response = session.post(f"{base_url}/auth/login", data=login_data)
        print(f"登录状态: {login_response.status_code}")
        
        if login_response.status_code != 200:
            print("登录失败")
            return
        
        # 测试编辑小说页面
        test_novel_id = 228  # 书剑恩仇录
        
        print(f"\n测试编辑小说页面 (ID: {test_novel_id})")
        edit_response = session.get(f"{base_url}/admin/novel/{test_novel_id}/edit")
        print(f"编辑页面状态码: {edit_response.status_code}")
        
        # 测试章节管理页面
        print(f"\n测试章节管理页面 (ID: {test_novel_id})")
        chapters_response = session.get(f"{base_url}/admin/novel/{test_novel_id}/chapters")
        print(f"章节管理页面状态码: {chapters_response.status_code}")
        
        # 测试添加章节页面
        print(f"\n测试添加章节页面 (ID: {test_novel_id})")
        add_chapter_response = session.get(f"{base_url}/admin/novel/{test_novel_id}/chapter/add")
        print(f"添加章节页面状态码: {add_chapter_response.status_code}")
        
        # 获取第一个章节ID来测试编辑
        import pymysql
        config = {
            'host': 'localhost',
            'port': 3306,
            'user': 'root',
            'password': 'xyk150452',
            'database': 'wuxia_novel_platform',
            'charset': 'utf8mb4'
        }
        
        connection = pymysql.connect(**config)
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM chapter WHERE novel_id = %s LIMIT 1", (test_novel_id,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if result:
            chapter_id = result[0]
            print(f"\n测试编辑章节页面 (章节ID: {chapter_id})")
            edit_chapter_response = session.get(f"{base_url}/admin/chapter/{chapter_id}/edit")
            print(f"编辑章节页面状态码: {edit_chapter_response.status_code}")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_edit_functions()
