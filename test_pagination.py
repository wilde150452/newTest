#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

def test_pagination_display():
    """测试分页显示"""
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
        
        # 测试小说管理页面的分页
        print("\n=== 测试小说管理分页显示 ===")
        
        # 获取小说管理页面
        novels_response = session.get(f"{base_url}/admin/novels")
        print(f"小说管理页面状态码: {novels_response.status_code}")
        
        if novels_response.status_code == 200:
            # 检查页面内容中是否包含分页相关的CSS类
            page_content = novels_response.text
            
            # 检查分页容器
            if 'class="pagination"' in page_content:
                print("✅ 找到分页容器")
            else:
                print("❌ 未找到分页容器")
            
            # 检查分页链接
            if 'class="page-link"' in page_content:
                print("✅ 找到分页链接")
            else:
                print("❌ 未找到分页链接")
            
            # 检查flex布局
            if 'display: flex' in page_content and 'justify-content: center' in page_content:
                print("✅ 分页使用flex横向布局")
            else:
                print("❌ 分页布局可能有问题")
            
            # 检查是否有足够的小说数据来触发分页
            if 'novels.pages > 1' in page_content:
                print("✅ 分页逻辑正确")
            else:
                print("ℹ️ 当前数据不足，分页未显示")
        
        # 测试用户管理页面的分页
        print("\n=== 测试用户管理分页显示 ===")
        
        users_response = session.get(f"{base_url}/admin/users")
        print(f"用户管理页面状态码: {users_response.status_code}")
        
        if users_response.status_code == 200:
            users_content = users_response.text
            
            if 'class="pagination"' in users_content:
                print("✅ 用户管理页面找到分页容器")
            else:
                print("❌ 用户管理页面未找到分页容器")
        
        print("\n✅ 分页显示测试完成！")
        print("请手动访问以下链接检查分页是否为横向显示：")
        print(f"小说管理: {base_url}/admin/novels")
        print(f"用户管理: {base_url}/admin/users")
        
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    test_pagination_display()
