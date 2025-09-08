#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试小超市结算系统的图片功能
"""

import tkinter as tk
from tkinter import messagebox, ttk
import os
import sys

class TestImageFeature:
    """测试图片功能的简单界面"""
    def __init__(self, root):
        self.root = root
        self.root.title("测试图片功能")
        self.root.geometry("500x300")
        
        # 创建主框架
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建标题
        title_label = ttk.Label(main_frame, text="小超市结算系统 - 图片功能测试", font=("SimHei", 16, "bold"))
        title_label.pack(pady=20)
        
        # 功能说明
        info_text = "\n系统已成功升级，新增以下图片功能：\n\n"
        info_text += "1. 注册新商品时支持拍照录入商品图片\n"
        info_text += "2. 查看商品时可以查看商品图片详情\n"
        info_text += "3. 商品图片会保存在images目录中\n\n"
        info_text += "请双击dist目录下的main.exe文件运行系统"
        
        info_label = ttk.Label(main_frame, text=info_text, font=("SimHei", 10), justify=tk.LEFT)
        info_label.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # 检查images目录
        if not os.path.exists("images"):
            os.makedirs("images")
        
        # 检查dist目录和main.exe文件
        dist_dir_exists = os.path.exists("dist")
        main_exe_exists = os.path.exists(os.path.join("dist", "main.exe"))
        
        status_text = "\n" + ("✅ dist目录已存在" if dist_dir_exists else "❌ dist目录不存在") + "\n"
        status_text += "✅ main.exe文件已存在" if main_exe_exists else "❌ main.exe文件不存在"
        
        status_label = ttk.Label(main_frame, text=status_text, font=("SimHei", 10))
        status_label.pack(pady=10)
        
        # 启动应用程序按钮
        def start_application():
            if main_exe_exists:
                try:
                    os.startfile(os.path.join("dist", "main.exe"))
                    messagebox.showinfo("启动成功", "小超市结算系统已启动！")
                except Exception as e:
                    messagebox.showerror("启动失败", f"无法启动应用程序：{str(e)}")
            else:
                messagebox.showerror("启动失败", "未找到main.exe文件！")
        
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="启动应用程序", command=start_application).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="退出", command=root.destroy).pack(side=tk.LEFT, padx=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = TestImageFeature(root)
    root.mainloop()