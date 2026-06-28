import tkinter as tk
from tkinter import ttk
import logging

class FourQuadrantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("四象限界面")
        self.root.geometry("1920x1080")
        
        # 配置日志
        self.setup_logging()
        
        # 创建四个象限框架
        self.create_quadrants()
        
        # 在右上象限添加控制按钮
        self.create_control_buttons()
        
        # 在右下象限添加日志显示
        self.create_log_display()
        
        # 在左上和左下象限添加视频流占位符
        self.create_video_placeholders()
        
    def setup_logging(self):
        """设置日志系统"""
        self.logger = logging.getLogger('GUI_Logger')
        self.logger.setLevel(logging.INFO)
        
        # 创建一个处理器，用于将日志信息存储到内存中
        self.log_handler = logging.StreamHandler()
        self.log_handler.setLevel(logging.INFO)
        
        # 设置日志格式
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        self.log_handler.setFormatter(formatter)
        
        # 添加处理器到日志记录器
        self.logger.addHandler(self.log_handler)
        
    def create_quadrants(self):
        """创建四个等大的象限"""
        # 计算每个象限的宽度和高度
        quadrant_width = self.root.winfo_screenwidth() // 2
        quadrant_height = self.root.winfo_screenheight() // 2
        
        # 左上象限 - 视频流1
        self.top_left = tk.Frame(self.root, width=quadrant_width, height=quadrant_height, bg="#333333")
        self.top_left.grid(row=0, column=0, sticky="nsew")
        
        # 右上象限 - 控制按钮
        self.top_right = tk.Frame(self.root, width=quadrant_width, height=quadrant_height, bg="#444444")
        self.top_right.grid(row=0, column=1, sticky="nsew")
        
        # 左下象限 - 视频流2
        self.bottom_left = tk.Frame(self.root, width=quadrant_width, height=quadrant_height, bg="#333333")
        self.bottom_left.grid(row=1, column=0, sticky="nsew")
        
        # 右下象限 - 日志
        self.bottom_right = tk.Frame(self.root, width=quadrant_width, height=quadrant_height, bg="#222222")
        self.bottom_right.grid(row=1, column=1, sticky="nsew")
        
        # 配置网格权重，使得象限可以随窗口调整大小
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
    
    def create_control_buttons(self):
        """在右上象限创建控制按钮"""
        # 创建一个框架来容纳方向按钮
        control_frame = tk.Frame(self.top_right, bg="#444444")
        control_frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # 创建方向按钮
        self.up_button = tk.Button(control_frame, text="↑", font=("Arial", 20), width=3, command=lambda: self.log_action("向上"))
        self.up_button.grid(row=0, column=1, padx=5, pady=5)
        
        self.left_button = tk.Button(control_frame, text="←", font=("Arial", 20), width=3, command=lambda: self.log_action("向左"))
        self.left_button.grid(row=1, column=0, padx=5, pady=5)
        
        # 中心位置（后面会添加播放和停止按钮）
        center_label = tk.Label(control_frame, text="", bg="#444444", width=3)
        center_label.grid(row=1, column=1, padx=5, pady=5)
        
        self.right_button = tk.Button(control_frame, text="→", font=("Arial", 20), width=3, command=lambda: self.log_action("向右"))
        self.right_button.grid(row=1, column=2, padx=5, pady=5)
        
        self.down_button = tk.Button(control_frame, text="↓", font=("Arial", 20), width=3, command=lambda: self.log_action("向下"))
        self.down_button.grid(row=2, column=1, padx=5, pady=5)
        
        # 在方向按钮中心位置添加播放和停止按钮
        button_frame = tk.Frame(control_frame, bg="#444444")
        button_frame.grid(row=3, column=1, padx=5, pady=15)
        
        self.play_button = tk.Button(button_frame, text="▶", font=("Arial", 20), width=3, command=lambda: self.log_action("播放"))
        self.play_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = tk.Button(button_frame, text="■", font=("Arial", 20), width=3, command=lambda: self.log_action("停止"))
        self.stop_button.pack(side=tk.LEFT, padx=5)
    
    def create_log_display(self):
        """在右下象限创建日志显示区域"""
        # 创建一个标签
        log_label = tk.Label(self.bottom_right, text="用户日志", font=("Arial", 16), bg="#222222", fg="white")
        log_label.pack(pady=10)
        
        # 创建文本框用于显示日志
        self.log_text = tk.Text(self.bottom_right, height=20, width=60, bg="#333333", fg="white")
        self.log_text.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # 添加滚动条
        scrollbar = tk.Scrollbar(self.log_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.log_text.yview)
    
    def create_video_placeholders(self):
        """创建视频流占位符"""
        # 左上象限视频流占位符
        video1_label = tk.Label(self.top_left, text="视频流 1", font=("Arial", 24), bg="#333333", fg="white")
        video1_label.place(relx=0.5, rely=0.5, anchor="center")
        
        # 左下象限视频流占位符
        video2_label = tk.Label(self.bottom_left, text="视频流 2", font=("Arial", 24), bg="#333333", fg="white")
        video2_label.place(relx=0.5, rely=0.5, anchor="center")
    
    def log_action(self, action):
        """记录用户操作到日志"""
        self.logger.info(f"用户操作: {action}")
        self.update_log_display(f"用户操作: {action}")
    
    def update_log_display(self, message):
        """更新日志显示"""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)  # 自动滚动到最新日志

# 创建主应用程序
if __name__ == "__main__":
    root = tk.Tk()
    app = FourQuadrantGUI(root)
    root.mainloop()