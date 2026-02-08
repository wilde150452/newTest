#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests

def test_simple_recommend():
    """测试简化推荐功能"""
    base_url = "http://localhost:5000"
    
    # 测试未登录访问
    print("=== 测试未登录访问推荐页面 ===")
    response = requests.get(f"{base_url}/recommend-simple")
    print(f"未登录访问状态码: {response.status_code}")
    
    # 登录
    session = requests.Session()
    login_data = {
        'username': 'testuser',
        'password': 'test123'
    }
    
    try:
        login_response = session.post(f"{base_url}/auth/login", data=login_data)
        print(f"\n登录状态: {login_response.status_code}")
        
        if login_response.status_code != 200:
            print("登录失败")
            return
        
        # 测试推荐主页面
        print("\n=== 测试推荐主页面 ===")
        recommend_response = session.get(f"{base_url}/recommend-simple")
        print(f"推荐主页面状态码: {recommend_response.status_code}")
        
        # 测试热门推荐
        print("\n=== 测试热门推荐 ===")
        popular_response = session.get(f"{base_url}/recommend-simple/popular")
        print(f"热门推荐状态码: {popular_response.status_code}")
        
        # 测试最新推荐
        print("\n=== 测试最新推荐 ===")
        latest_response = session.get(f"{base_url}/recommend-simple/latest")
        print(f"最新推荐状态码: {latest_response.status_code}")
        
        # 测试收藏推荐
        print("\n=== 测试收藏推荐 ===")
        collection_response = session.get(f"{base_url}/recommend-simple/collection")
        print(f"收藏推荐状态码: {collection_response.status_code}")
        
        print("\n✅ 简化推荐功能测试完成！")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_simple_recommend()
