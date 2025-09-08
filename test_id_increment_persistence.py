#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试小超市结算系统的商品ID自增和数据持久化功能
"""

import os
import json
import time

# 测试前清理测试数据
if os.path.exists("products_data.json"):
    print("清理之前的测试数据...")
    # 备份当前数据
    if os.path.exists("products_data_backup.json"):
        os.remove("products_data_backup.json")
    os.rename("products_data.json", "products_data_backup.json")
    print("数据已备份为products_data_backup.json")

print("\n=== 测试商品ID自增和数据持久化功能 ===\n")
print("请按照以下步骤操作：")
print(1. "运行此测试脚本")
print(2. "启动主程序：main.py")
print(3. "注册几个新商品，观察ID是否自动递增")
print(4. "关闭主程序")
print(5. "重新启动主程序，检查商品是否正确加载")
print(6. "查看此测试脚本的结果\n")

input("按Enter键继续...")

# 启动主程序
print("\n启动主程序...")
import subprocess
import sys

process = subprocess.Popen([sys.executable, "main.py"])

print("主程序已启动，请注册几个新商品，然后关闭程序。")
print("完成后回到此窗口按Enter键继续测试...")
input()

# 检查数据文件是否存在
if os.path.exists("products_data.json"):
    print("\n检测到数据文件products_data.json已创建！")
    
    # 读取并显示数据
    with open("products_data.json", 'r', encoding='utf-8') as f:
        products = json.load(f)
        
    print(f"\n保存的商品数量: {len(products)}")
    print("\n商品列表（ID应该是递增的）:")
    
    # 按ID排序商品
    products_sorted = sorted(products, key=lambda x: x['product_id'])
    
    for product in products_sorted:
        print(f"- ID: {product['product_id']}, 名称: {product['name']}, 价格: {product['price']}")
        
    # 检查ID是否自增
    ids = [p['product_id'] for p in products_sorted if p['product_id'].isdigit()]
    numeric_ids = [int(id) for id in ids]
    
    if len(numeric_ids) > 1:
        is_sequential = all(numeric_ids[i] == numeric_ids[i-1] + 1 for i in range(1, len(numeric_ids)))
        if is_sequential:
            print("\n✓ 测试通过：商品ID正确自增！")
        else:
            print("\n✗ 测试失败：商品ID不是连续自增的！")
    else:
        print("\n注意：商品数量不足，无法验证ID自增序列")
else:
    print("\n✗ 测试失败：未找到数据文件products_data.json！")
    
# 恢复备份数据（如果有）
if os.path.exists("products_data_backup.json"):
    print("\n是否恢复原始数据？")
    choice = input("输入'y'恢复，其他键不恢复：").lower()
    if choice == 'y':
        # 先删除测试生成的数据文件
        if os.path.exists("products_data.json"):
            os.remove("products_data.json")
        # 恢复备份
        os.rename("products_data_backup.json", "products_data.json")
        print("数据已恢复！")
    else:
        # 删除备份文件
        os.remove("products_data_backup.json")
        print("备份文件已删除！")

print("\n测试完成！")
input("按Enter键退出...")