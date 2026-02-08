#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests

def test_ranking():
    """测试热门推荐榜单"""
    base_url = "http://localhost:5000"
    
    # 登录
    session = requests.Session()
    login_data = {
        'username': 'testuser',
        'password': 'test123'
    }
    
    try:
        login_response = session.post(f"{base_url}/auth/login", data=login_data)
        print(f"登录状态: {login_response.status_code}")
        
        if login_response.status_code != 200:
            print("登录失败")
            return
        
        # 测试榜单页面
        print("\n=== 测试热门推荐榜单 ===")
        ranking_response = session.get(f"{base_url}/recommend-simple/ranking")
        print(f"榜单页面状态码: {ranking_response.status_code}")
        
        if ranking_response.status_code == 200:
            content = ranking_response.text
            if "🌹" in content:
                print("✅ 榜单页面包含🌹收藏数显示")
            if "TOP 20" in content:
                print("✅ 榜单页面显示TOP 20榜单")
            if "🏆" in content:
                print("✅ 榜单页面包含排名标识")
            if "📊" in content:
                print("✅ 榜单页面包含统计信息")
        
        print("\n✅ 热门推荐榜单测试完成！")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_ranking()
