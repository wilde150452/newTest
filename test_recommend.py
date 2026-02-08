#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_recommend_functions():
    """测试推荐功能"""
    base_url = "http://localhost:5000"
    
    # 测试未登录访问
    print("=== 测试未登录访问推荐页面 ===")
    response = requests.get(f"{base_url}/recommend")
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
        recommend_response = session.get(f"{base_url}/recommend")
        print(f"推荐主页面状态码: {recommend_response.status_code}")
        
        # 测试推荐API
        print("\n=== 测试推荐API ===")
        api_response = session.get(f"{base_url}/recommend/api/recommend")
        print(f"推荐API状态码: {api_response.status_code}")
        
        if api_response.status_code == 200:
            data = api_response.json()
            print(f"推荐数据类型: {list(data.keys())}")
            
            # 检查各种推荐类型
            for key, value in data.items():
                if isinstance(value, list):
                    print(f"  {key}: {len(value)} 个推荐")
                elif isinstance(value, dict):
                    print(f"  {key}: {list(value.keys())}")
        
        # 测试热门推荐
        print("\n=== 测试热门推荐页面 ===")
        popular_response = session.get(f"{base_url}/recommend/popular")
        print(f"热门推荐页面状态码: {popular_response.status_code}")
        
        # 测试最新推荐
        print("\n=== 测试最新推荐页面 ===")
        latest_response = session.get(f"{base_url}/recommend/latest")
        print(f"最新推荐页面状态码: {latest_response.status_code}")
        
        # 测试收藏推荐
        print("\n=== 测试收藏推荐页面 ===")
        collection_response = session.get(f"{base_url}/recommend/collection")
        print(f"收藏推荐页面状态码: {collection_response.status_code}")
        
        # 测试小说详情推荐
        print("\n=== 测试小说详情推荐 ===")
        detail_response = session.get(f"{base_url}/recommend/novel/1")
        print(f"小说详情推荐状态码: {detail_response.status_code}")
        
        # 测试收藏API
        print("\n=== 测试收藏API ===")
        novel_id = 1
        toggle_response = session.post(
            f"{base_url}/api/collection/toggle",
            json={'novel_id': novel_id},
            headers={'Content-Type': 'application/json'}
        )
        print(f"收藏切换API状态码: {toggle_response.status_code}")
        
        if toggle_response.status_code == 200:
            result = toggle_response.json()
            print(f"收藏操作结果: {result}")
        
        # 测试收藏状态API
        print("\n=== 测试收藏状态API ===")
        status_response = session.get(f"{base_url}/api/collection/status/{novel_id}")
        print(f"收藏状态API状态码: {status_response.status_code}")
        
        if status_response.status_code == 200:
            status = status_response.json()
            print(f"收藏状态: {status}")
        
        print("\n✅ 推荐功能测试完成！")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_recommend_functions()
