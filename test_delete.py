#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_delete_api():
    """测试删除API"""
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
        
        # 获取小说列表
        novels_response = session.get(f"{base_url}/admin/novels")
        print(f"获取小说列表状态: {novels_response.status_code}")
        
        # 测试删除一个小说（使用一个不存在的ID来测试）
        test_novel_id = 9999
        
        delete_response = session.post(
            f"{base_url}/admin/novel/{test_novel_id}/delete",
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"删除API状态码: {delete_response.status_code}")
        print(f"删除API响应: {delete_response.text}")
        
        # 测试用户切换状态
        test_user_id = 1
        
        toggle_response = session.post(
            f"{base_url}/admin/user/{test_user_id}/toggle",
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"用户切换状态码: {toggle_response.status_code}")
        print(f"用户切换响应: {toggle_response.text}")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_delete_api()
