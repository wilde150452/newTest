#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests

def simple_test():
    """简单测试分页"""
    try:
        # 直接访问页面，不登录
        response = requests.get("http://localhost:5000/admin/novels", timeout=5)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            content = response.text
            
            # 查找分页相关内容
            if "pagination" in content:
                print("✅ 找到分页相关内容")
                
                # 查找具体的分页元素
                if 'class="page-link"' in content:
                    print("✅ 找到分页链接")
                    
                # 查找页码
                import re
                page_numbers = re.findall(r'<span class="page-link">(\d+)</span>', content)
                if page_numbers:
                    print(f"找到页码: {page_numbers}")
                    
                # 查找上一页/下一页
                if "上一页" in content and "下一页" in content:
                    print("✅ 找到上一页/下一页链接")
                    
            else:
                print("❌ 未找到分页内容")
                
            # 查找表格
            if '<table class="table">' in content:
                print("✅ 找到表格")
                tr_count = content.count('<tr>')
                print(f"表格行数: {tr_count}")
                
        else:
            print(f"访问失败，状态码: {response.status_code}")
            
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == '__main__':
    simple_test()
