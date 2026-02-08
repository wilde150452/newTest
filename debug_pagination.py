#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests

def debug_pagination():
    """调试分页问题"""
    base_url = "http://localhost:5000"
    
    # 登录
    session = requests.Session()
    login_data = {'username': 'admin', 'password': 'admin123'}
    login_response = session.post(f"{base_url}/auth/login", data=login_data)
    
    if login_response.status_code != 200:
        print("登录失败")
        return
    
    # 获取小说管理页面
    novels_response = session.get(f"{base_url}/admin/novels")
    
    if novels_response.status_code == 200:
        # 检查页面内容
        content = novels_response.text
        
        print("=== 分页调试信息 ===")
        
        # 查找分页相关的信息
        if "novels.pages" in content:
            print("✅ 找到 novels.pages 变量")
        else:
            print("❌ 未找到 novels.pages 变量")
        
        if "novels.has_prev" in content:
            print("✅ 找到 novels.has_prev 变量")
        else:
            print("❌ 未找到 novels.has_prev 变量")
        
        if "novels.has_next" in content:
            print("✅ 找到 novels.has_next 变量")
        else:
            print("❌ 未找到 novels.has_next 变量")
        
        if "novels.iter_pages" in content:
            print("✅ 找到 novels.iter_pages 变量")
        else:
            print("❌ 未找到 novels.iter_pages 变量")
        
        # 检查分页HTML结构
        if '<!-- 分页 -->' in content:
            print("✅ 找到分页注释")
            # 提取分页部分
            start = content.find('<!-- 分页 -->')
            end = content.find('</div>', start)
            if start != -1 and end != -1:
                pagination_section = content[start:end+6]
                print("分页HTML片段:")
                print(pagination_section[:500] + "...")
        
        # 检查是否有足够的小说数据
        if 'novels.items' in content:
            print("✅ 找到 novels.items 变量")
        else:
            print("❌ 未找到 novels.items 变量")
        
        # 检查表格内容
        if '<table class="table">' in content:
            print("✅ 找到表格")
            # 统计表格行数
            table_start = content.find('<table class="table">')
            table_end = content.find('</table>', table_start)
            if table_start != -1 and table_end != -1:
                table_content = content[table_start:table_end]
                row_count = table_content.count('<tr>')
                print(f"表格行数: {row_count}")
                if row_count > 1:  # 标题行 + 至少一行数据
                    print("✅ 表格有数据")
                else:
                    print("❌ 表格没有数据")

if __name__ == '__main__':
    debug_pagination()
