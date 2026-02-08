#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_search_functions():
    """测试搜索功能"""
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
        
        # 测试小说搜索
        print("\n=== 小说搜索测试 ===")
        
        # 搜索金庸
        print("1. 搜索金庸小说...")
        search_response = session.get(f"{base_url}/admin/novels?search=金庸")
        print(f"搜索金庸状态码: {search_response.status_code}")
        
        # 搜索三国演义
        print("2. 搜索三国演义...")
        search_response = session.get(f"{base_url}/admin/novels?search=三国演义")
        print(f"搜索三国演义状态码: {search_response.status_code}")
        
        # 分类筛选
        print("3. 筛选古典名著...")
        category_response = session.get(f"{base_url}/admin/novels?category=古典名著")
        print(f"分类筛选状态码: {category_response.status_code}")
        
        # 排序测试
        print("4. 按阅读量排序...")
        sort_response = session.get(f"{base_url}/admin/novels?sort=read_count")
        print(f"排序测试状态码: {sort_response.status_code}")
        
        # 测试用户搜索
        print("\n=== 用户搜索测试 ===")
        
        # 搜索用户
        print("1. 搜索testuser...")
        user_search_response = session.get(f"{base_url}/admin/users?search=testuser")
        print(f"用户搜索状态码: {user_search_response.status_code}")
        
        # 筛选管理员
        print("2. 筛选管理员...")
        admin_filter_response = session.get(f"{base_url}/admin/users?role=admin")
        print(f"管理员筛选状态码: {admin_filter_response.status_code}")
        
        # 筛选正常用户
        print("3. 筛选正常用户...")
        active_filter_response = session.get(f"{base_url}/admin/users?status=active")
        print(f"正常用户筛选状态码: {active_filter_response.status_code}")
        
        print("\n✅ 搜索功能测试完成！")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_search_functions()
