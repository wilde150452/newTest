#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os

def find_missing_files():
    """查找缺失的文件"""
    base_path = "武侠小说合集/五大家武侠小说合集"
    
    # 要查找的文件
    files_to_find = [
        "01剑气长江.txt",
        "02江山如画.txt", 
        "03两广豪杰.txt",
        "01温柔一刀.txt",
        "02一怒拔剑.txt",
        "03惊艳一枪.txt"
    ]
    
    print("🔍 正在查找缺失的文件...")
    
    for root, dirs, files in os.walk(base_path):
        for file in files:
            if file in files_to_find:
                full_path = os.path.join(root, file)
                print(f"  ✅ 找到: {full_path}")
                files_to_find.remove(file)
    
    print(f"\n❌ 未找到的文件:")
    for file in files_to_find:
        print(f"  - {file}")

if __name__ == '__main__':
    find_missing_files()
