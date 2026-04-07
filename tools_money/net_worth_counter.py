import tkinter as tk
from tkinter import ttk
import json
import os

class NetWorthCounter:
    def __init__(self, root):
        self.root = root
        self.root.title("身价计数器")
        self.root.geometry("400x400")
        self.root.resizable(False, False)
        
        # 变量初始化
        self.per_second = 0
        self.total = 0
        self.timer = None
        self.config_file = "net_worth_config.json"
        
        # 加载上次保存的配置
        self.load_config()
        
        # 创建输入面板
        self.create_input_panel()
        
        # 创建计数器页面
        self.create_counter_page()
    
    def load_config(self):
        """加载上次保存的配置"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.salary_var = tk.DoubleVar(value=config.get('salary', 10000))
                    self.days_var = tk.IntVar(value=config.get('days', 22))
                    self.hours_var = tk.DoubleVar(value=config.get('hours', 8))
            except Exception:
                # 如果加载失败，使用默认值
                self.salary_var = tk.DoubleVar(value=10000)
                self.days_var = tk.IntVar(value=22)
                self.hours_var = tk.DoubleVar(value=8)
        else:
            # 如果文件不存在，使用默认值
            self.salary_var = tk.DoubleVar(value=10000)
            self.days_var = tk.IntVar(value=22)
            self.hours_var = tk.DoubleVar(value=8)
    
    def save_config(self):
        """保存当前配置"""
        config = {
            'salary': self.salary_var.get(),
            'days': self.days_var.get(),
            'hours': self.hours_var.get()
        }
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
        except Exception:
            pass
    
    def create_input_panel(self):
        """创建输入参数面板"""
        self.input_panel = ttk.Frame(self.root, padding="20")
        self.input_panel.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        ttk.Label(self.input_panel, text="设置参数", font=("Arial", 14, "bold")).pack(pady=(0, 20))
        
        # 月收入输入
        salary_frame = ttk.Frame(self.input_panel)
        salary_frame.pack(fill=tk.X, pady=10)
        ttk.Label(salary_frame, text="月收入（元）:").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Entry(salary_frame, textvariable=self.salary_var, width=15).pack(side=tk.RIGHT)
        
        # 月工作天数输入
        days_frame = ttk.Frame(self.input_panel)
        days_frame.pack(fill=tk.X, pady=10)
        ttk.Label(days_frame, text="月工作天数:").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Entry(days_frame, textvariable=self.days_var, width=15).pack(side=tk.RIGHT)
        
        # 每日工作时长输入
        hours_frame = ttk.Frame(self.input_panel)
        hours_frame.pack(fill=tk.X, pady=10)
        ttk.Label(hours_frame, text="每日工作时长（小时）:").pack(side=tk.LEFT, padx=(0, 10))
        ttk.Entry(hours_frame, textvariable=self.hours_var, width=15).pack(side=tk.RIGHT)
        
        # 按钮
        button_frame = ttk.Frame(self.input_panel)
        button_frame.pack(fill=tk.X, pady=20)
        
        ttk.Button(button_frame, text="开始计数", command=self.start_count).pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)
        ttk.Button(button_frame, text="关闭", command=self.close_panel).pack(side=tk.RIGHT, fill=tk.X, expand=True)
    
    def create_counter_page(self):
        """创建计数器页面"""
        self.counter_page = ttk.Frame(self.root, padding="20")
        # 初始隐藏
        self.counter_page.pack_forget()
        
        # 每秒收益
        ttk.Label(self.counter_page, text="当前每秒收益", font=("Arial", 12)).pack(pady=(0, 5))
        self.per_second_var = tk.StringVar(value="¥0.0000")
        ttk.Label(self.counter_page, textvariable=self.per_second_var, font=("Arial", 24, "bold")).pack(pady=(0, 30))
        
        # 已赚取
        ttk.Label(self.counter_page, text="已赚取", font=("Arial", 12)).pack(pady=(0, 5))
        self.total_var = tk.StringVar(value="¥0.00")
        ttk.Label(self.counter_page, textvariable=self.total_var, font=("Arial", 32, "bold")).pack(pady=(0, 40))
        
        # 重新设置按钮
        ttk.Button(self.counter_page, text="重新设置", command=self.show_panel).pack()
    
    def start_count(self):
        """开始计算"""
        salary = self.salary_var.get()
        days = self.days_var.get()
        hours = self.hours_var.get()
        
        # 核心公式
        total_seconds = days * hours * 3600
        if total_seconds > 0:
            self.per_second = salary / total_seconds
        else:
            self.per_second = 0
        
        # 显示每秒金额
        self.per_second_var.set(f"¥{self.per_second:.4f}")
        
        # 保存配置
        self.save_config()
        
        # 重置并启动计时器
        self.reset_timer()
        self.total = 0
        self.timer = self.root.after(100, self.update_total)
        
        self.close_panel()
    
    def update_total(self):
        """更新总金额"""
        self.total += self.per_second
        self.total_var.set(f"¥{self.total:.2f}")
        self.timer = self.root.after(100, self.update_total)
    
    def reset_timer(self):
        """重置计时器"""
        if self.timer:
            self.root.after_cancel(self.timer)
            self.timer = None
    
    def close_panel(self):
        """关闭输入面板，显示计数器页面"""
        self.input_panel.pack_forget()
        self.counter_page.pack(fill=tk.BOTH, expand=True)
    
    def show_panel(self):
        """显示输入面板，关闭计数器页面"""
        self.reset_timer()
        self.counter_page.pack_forget()
        self.input_panel.pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = NetWorthCounter(root)
    root.mainloop()