#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mac运行EXE程序工具

这个应用程序允许用户在Mac系统上通过Wine运行Windows的EXE程序。
它提供了一个简单的图形界面，方便用户选择EXE文件并运行它们。
"""

import os
import sys
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import logging
import platform

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("mac_exe_runner.log"),
        logging.StreamHandler()
    ]
)

class MacExeRunner:
    """Mac EXE程序运行器主类"""
    
    def __init__(self, root):
        """初始化应用程序"""
        self.root = root
        self.root.title("Mac运行EXE程序")
        self.root.geometry("600x400")
        self.root.resizable(True, True)
        self.root.iconbitmap(self._get_icon_path())
        
        self.exe_path = tk.StringVar()
        self.wine_prefix = tk.StringVar(value="~/.wine")
        self.is_wine_installed = self._check_wine_installation()
        
        self._create_widgets()
        self._configure_styles()
        
        # 检查系统类型
        if platform.system() != "Darwin":
            messagebox.showwarning("系统警告", "此应用程序设计用于Mac系统。在当前系统上可能无法正常工作。")
        
    def _get_icon_path(self):
        """获取应用图标路径"""
        # 在实际应用中，这里应该返回真实的图标文件路径
        return ""
    
    def _check_wine_installation(self):
        """检查Wine是否已安装"""
        try:
            result = subprocess.run(["which", "wine"], capture_output=True, text=True)
            is_installed = result.returncode == 0
            if not is_installed:
                logging.warning("未检测到Wine安装。请先安装Wine。")
            return is_installed
        except Exception as e:
            logging.error(f"检查Wine安装时出错: {str(e)}")
            return False
    
    def _configure_styles(self):
        """配置界面样式"""
        style = ttk.Style()
        style.configure("TButton", font=('Arial', 10))
        style.configure("TLabel", font=('Arial', 10))
        style.configure("Header.TLabel", font=('Arial', 16, 'bold'))
    
    def _create_widgets(self):
        """创建界面组件"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题标签
        header_label = ttk.Label(main_frame, text="Mac运行EXE程序", style="Header.TLabel")
        header_label.pack(pady=(0, 20))
        
        # Wine状态标签
        status_text = "Wine已安装" if self.is_wine_installed else "Wine未安装"
        status_color = "green" if self.is_wine_installed else "red"
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(0, 20))
        
        status_label = ttk.Label(status_frame, text=f"Wine状态: ")
        status_label.pack(side=tk.LEFT)
        
        status_value_label = ttk.Label(status_frame, text=status_text)
        status_value_label.config(foreground=status_color)
        status_value_label.pack(side=tk.LEFT)
        
        if not self.is_wine_installed:
            install_button = ttk.Button(status_frame, text="安装Wine", command=self._install_wine)
            install_button.pack(side=tk.RIGHT)
        
        # EXE文件选择
        file_frame = ttk.Frame(main_frame)
        file_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(file_frame, text="选择EXE文件:").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Entry(file_frame, textvariable=self.exe_path, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(file_frame, text="浏览", command=self._browse_exe).pack(side=tk.RIGHT, padx=(10, 0))
        
        # Wine前缀设置
        prefix_frame = ttk.Frame(main_frame)
        prefix_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(prefix_frame, text="Wine前缀:").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Entry(prefix_frame, textvariable=self.wine_prefix, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(prefix_frame, text="浏览", command=self._browse_prefix).pack(side=tk.RIGHT, padx=(10, 0))
        
        # 运行按钮
        run_frame = ttk.Frame(main_frame)
        run_frame.pack(fill=tk.X, pady=(20, 0))
        
        self.run_button = ttk.Button(run_frame, text="运行程序", command=self._run_exe, width=20)
        self.run_button.pack()
        
        # 日志文本框
        log_label = ttk.Label(main_frame, text="运行日志:")
        log_label.pack(anchor=tk.W, pady=(20, 5))
        
        log_frame = ttk.Frame(main_frame)
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = tk.Text(log_frame, wrap=tk.WORD, height=10)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(log_frame, command=self.log_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.log_text.config(yscrollcommand=scrollbar.set)
        
        # 添加一些说明文本
        info_text = """
        使用说明:
        1. 确保已安装Wine（可以点击上方按钮安装）
        2. 选择要运行的EXE文件
        3. 可选：设置自定义Wine前缀目录
        4. 点击"运行程序"按钮启动EXE文件
        
        注意：并非所有Windows程序都能在Wine下完美运行。
        """
        info_label = ttk.Label(main_frame, text=info_text, justify=tk.LEFT)
        info_label.pack(fill=tk.X, pady=(20, 0))
    
    def _browse_exe(self):
        """浏览并选择EXE文件"""
        file_path = filedialog.askopenfilename(
            title="选择EXE文件",
            filetypes=[("EXE文件", "*.exe"), ("所有文件", "*")]
        )
        if file_path:
            self.exe_path.set(file_path)
            logging.info(f"选择了EXE文件: {file_path}")
    
    def _browse_prefix(self):
        """浏览并选择Wine前缀目录"""
        dir_path = filedialog.askdirectory(title="选择Wine前缀目录")
        if dir_path:
            self.wine_prefix.set(dir_path)
            logging.info(f"选择了Wine前缀目录: {dir_path}")
    
    def _install_wine(self):
        """尝试安装Wine"""
        if platform.system() != "Darwin":
            messagebox.showerror("错误", "此安装方法仅适用于Mac系统。")
            return
        
        # 这里提供安装Wine的指导
        messagebox.showinfo(
            "安装Wine",
            "在Mac上安装Wine的推荐方法：\n\n" 
            "1. 使用Homebrew安装：打开终端并运行\n" 
            "   /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"\n" 
            "   brew install --cask wine-stable\n\n" 
            "2. 或直接从官方网站下载WineBottler：\n" 
            "   https://winebottler.kronenberg.org/\n\n" 
            "安装完成后，请重启此应用程序。"
        )
    
    def _run_exe(self):
        """运行选择的EXE文件"""
        exe_path = self.exe_path.get().strip()
        if not exe_path:
            messagebox.showerror("错误", "请选择要运行的EXE文件。")
            return
        
        if not os.path.isfile(exe_path):
            messagebox.showerror("错误", f"找不到文件: {exe_path}")
            return
        
        if not self.is_wine_installed:
            messagebox.showerror("错误", "未检测到Wine安装。请先安装Wine。")
            return
        
        # 展开波浪号
        wine_prefix = os.path.expanduser(self.wine_prefix.get().strip())
        
        # 确保Wine前缀目录存在
        if not os.path.exists(wine_prefix):
            try:
                os.makedirs(wine_prefix)
                self._log(f"创建了Wine前缀目录: {wine_prefix}")
            except Exception as e:
                messagebox.showerror("错误", f"无法创建Wine前缀目录: {str(e)}")
                return
        
        # 构建运行命令
        cmd = ["wine", exe_path]
        env = os.environ.copy()
        env["WINEPREFIX"] = wine_prefix
        
        self._log(f"正在运行: {' '.join(cmd)}")
        self._log(f"Wine前缀: {wine_prefix}")
        
        try:
            # 运行程序
            subprocess.Popen(cmd, env=env)
            self._log("程序已启动！")
            messagebox.showinfo("成功", "程序已成功启动！")
        except Exception as e:
            error_msg = f"运行程序时出错: {str(e)}"
            self._log(error_msg)
            messagebox.showerror("错误", error_msg)
    
    def _log(self, message):
        """记录消息到日志窗口"""
        logging.info(message)
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)

def main():
    """主函数"""
    try:
        root = tk.Tk()
        app = MacExeRunner(root)
        root.mainloop()
    except Exception as e:
        logging.error(f"应用程序崩溃: {str(e)}")
        print(f"错误: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()