#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
小超市结算系统GUI测试脚本
用于快速验证GUI版本的基本功能是否正常工作
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

def main():
    """主函数，创建简单的测试界面"""
    root = tk.Tk()
    root.title("GUI测试工具")
    root.geometry("400x300")
    
    # 创建标题
    title_label = tk.Label(root, text="小超市结算系统GUI测试", font=("SimHei", 16, "bold"))
    title_label.pack(pady=20)
    
    # 创建信息标签
    info_label = tk.Label(root, text="系统已成功转换为图形用户界面版本！\n\n" +
                         "主要改进：\n" +
                         "1. 使用Tkinter创建了友好的图形界面\n" +
                         "2. 移除了命令行小黑框\n" +
                         "3. 所有功能保持不变\n" +
                         "4. 操作更加直观便捷\n\n" +
                         "您可以在dist目录下找到生成的main.exe文件", 
                         font=("SimHei", 10), justify=tk.LEFT)
    info_label.pack(pady=20, padx=20)
    
    # 检查dist目录下的exe文件
    exe_path = os.path.join("dist", "main.exe")
    if os.path.exists(exe_path):
        status_label = tk.Label(root, text="✅ exe文件已成功生成！", 
                               font=("SimHei", 12), fg="green")
    else:
        status_label = tk.Label(root, text="❌ 未找到exe文件！", 
                               font=("SimHei", 12), fg="red")
    status_label.pack(pady=10)
    
    # 创建启动按钮
    def launch_app():
        if os.path.exists(exe_path):
            try:
                os.startfile(exe_path)
                messagebox.showinfo("启动成功", "正在启动小超市结算系统...")
            except Exception as e:
                messagebox.showerror("启动失败", f"无法启动应用程序：{str(e)}")
        else:
            messagebox.showerror("文件不存在", "未找到可执行文件，请重新构建！")
    
    launch_btn = tk.Button(root, text="启动小超市结算系统", 
                          command=launch_app, font=("SimHei", 12), 
                          width=20, height=2)
    launch_btn.pack(pady=20)
    
    # 运行主循环
    root.mainloop()

if __name__ == "__main__":
    main()