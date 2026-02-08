#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_delete_real():
    """测试删除真实小说"""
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
        
        # 获取小说列表，找一个测试用的小说
        novels_response = session.get(f"{base_url}/admin/novels")
        print(f"获取小说列表状态: {novels_response.status_code}")
        
        # 测试删除小说ID 227 (三十三剑客图)
        test_novel_id = 227
        
        print(f"\n测试删除小说ID: {test_novel_id}")
        
        delete_response = session.post(
            f"{base_url}/admin/novel/{test_novel_id}/delete",
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"删除API状态码: {delete_response.status_code}")
        print(f"删除API响应: {delete_response.text}")
        
        # 检查响应是否为JSON
        try:
            json_response = delete_response.json()
            print(f"JSON解析成功: {json_response}")
        except:
            print("响应不是JSON格式")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_delete_real()
