import os
import shutil
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

class YOLODatasetCreator:
    def __init__(self, root):
        self.root = root
        self.root.title("YOLO 训练测试文件创建助手")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # 初始化文件列表
        self.train_img_files = []
        self.test_img_files = []
        self.train_label_files = []
        self.test_label_files = []
        
        self.create_widgets()
        
    def create_widgets(self):
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建标签框架
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 图像标签页
        img_frame = ttk.Frame(notebook, padding=10)
        notebook.add(img_frame, text="图像文件")
        
        # 标签文件标签页
        label_frame = ttk.Frame(notebook, padding=10)
        notebook.add(label_frame, text="标签文件")
        
        # 创建图像标签页内容
        self.create_img_tab(img_frame)
        
        # 创建标签文件标签页内容
        self.create_label_tab(label_frame)
        
        # 创建按钮
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        create_btn = ttk.Button(
            btn_frame, 
            text="创建 Dataset 文件夹", 
            command=self.create_dataset,
            style="Accent.TButton"
        )
        create_btn.pack(side=tk.RIGHT, padx=5)
        
        # 设置样式
        style = ttk.Style()
        style.configure("Accent.TButton", font=("Arial", 10, "bold"), foreground="blue")
        
    def create_img_tab(self, parent):
        # 训练图像部分
        train_frame = ttk.LabelFrame(parent, text="训练图像", padding=10)
        train_frame.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        
        train_btn = ttk.Button(
            train_frame, 
            text="选择训练图像文件", 
            command=lambda: self.select_files("训练图像", self.train_img_files, self.train_img_list)
        )
        train_btn.pack(fill=tk.X, pady=5)
        
        self.train_img_list = tk.Listbox(train_frame, height=10)
        self.train_img_list.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(train_frame, orient="vertical", command=self.train_img_list.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.train_img_list.config(yscrollcommand=scrollbar.set)
        
        clear_btn = ttk.Button(
            train_frame, 
            text="清除列表", 
            command=lambda: self.clear_list("训练图像", self.train_img_files, self.train_img_list)
        )
        clear_btn.pack(fill=tk.X, pady=5)
        
        # 测试图像部分
        test_frame = ttk.LabelFrame(parent, text="测试图像", padding=10)
        test_frame.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")
        
        test_btn = ttk.Button(
            test_frame, 
            text="选择测试图像文件", 
            command=lambda: self.select_files("测试图像", self.test_img_files, self.test_img_list)
        )
        test_btn.pack(fill=tk.X, pady=5)
        
        self.test_img_list = tk.Listbox(test_frame, height=10)
        self.test_img_list.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(test_frame, orient="vertical", command=self.test_img_list.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.test_img_list.config(yscrollcommand=scrollbar.set)
        
        clear_btn = ttk.Button(
            test_frame, 
            text="清除列表", 
            command=lambda: self.clear_list("测试图像", self.test_img_files, self.test_img_list)
        )
        clear_btn.pack(fill=tk.X, pady=5)
        
        # 配置网格权重
        parent.columnconfigure(0, weight=1)
        parent.columnconfigure(1, weight=1)
        parent.rowconfigure(0, weight=1)
    
    def create_label_tab(self, parent):
        # 训练标签部分
        train_frame = ttk.LabelFrame(parent, text="训练标签", padding=10)
        train_frame.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        
        train_btn = ttk.Button(
            train_frame, 
            text="选择训练标签文件", 
            command=lambda: self.select_files("训练标签", self.train_label_files, self.train_label_list)
        )
        train_btn.pack(fill=tk.X, pady=5)
        
        self.train_label_list = tk.Listbox(train_frame, height=10)
        self.train_label_list.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(train_frame, orient="vertical", command=self.train_label_list.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.train_label_list.config(yscrollcommand=scrollbar.set)
        
        clear_btn = ttk.Button(
            train_frame, 
            text="清除列表", 
            command=lambda: self.clear_list("训练标签", self.train_label_files, self.train_label_list)
        )
        clear_btn.pack(fill=tk.X, pady=5)
        
        # 测试标签部分
        test_frame = ttk.LabelFrame(parent, text="测试标签", padding=10)
        test_frame.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")
        
        test_btn = ttk.Button(
            test_frame, 
            text="选择测试标签文件", 
            command=lambda: self.select_files("测试标签", self.test_label_files, self.test_label_list)
        )
        test_btn.pack(fill=tk.X, pady=5)
        
        self.test_label_list = tk.Listbox(test_frame, height=10)
        self.test_label_list.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(test_frame, orient="vertical", command=self.test_label_list.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.test_label_list.config(yscrollcommand=scrollbar.set)
        
        clear_btn = ttk.Button(
            test_frame, 
            text="清除列表", 
            command=lambda: self.clear_list("测试标签", self.test_label_files, self.test_label_list)
        )
        clear_btn.pack(fill=tk.X, pady=5)
        
        # 配置网格权重
        parent.columnconfigure(0, weight=1)
        parent.columnconfigure(1, weight=1)
        parent.rowconfigure(0, weight=1)
    
    def select_files(self, file_type, file_list, list_widget):
        # 根据文件类型设置文件筛选器
        if "图像" in file_type:
            filetypes = (
                ("图像文件", "*.jpg *.jpeg *.png *.bmp"),
                ("所有文件", "*.*")
            )
        else:
            filetypes = (
                ("标签文件", "*.txt"),
                ("所有文件", "*.*")
            )
        
        files = filedialog.askopenfilenames(
            title=f"选择{file_type}文件",
            filetypes=filetypes
        )
        
        if files:
            file_list.extend(files)
            # 只显示文件名而不是完整路径
            for file in files:
                list_widget.insert(tk.END, os.path.basename(file))
    
    def clear_list(self, file_type, file_list, list_widget):
        file_list.clear()
        list_widget.delete(0, tk.END)
        messagebox.showinfo("清除成功", f"{file_type}列表已清空")
    
    def create_dataset(self):
        # 检查是否选择了文件
        if not (self.train_img_files or self.test_img_files or 
                self.train_label_files or self.test_label_files):
            messagebox.showwarning("警告", "请至少选择一个文件！")
            return
        
        # 选择保存位置
        save_dir = filedialog.askdirectory(
            title="选择 Dataset 保存位置"
        )
        
        if not save_dir:
            return
        
        # 创建dataset目录结构
        dataset_path = os.path.join(save_dir, "dataset")
        img_train_path = os.path.join(dataset_path, "images", "train")
        img_val_path = os.path.join(dataset_path, "images", "val")
        label_train_path = os.path.join(dataset_path, "labels", "train")
        label_val_path = os.path.join(dataset_path, "labels", "val")
        
        # 创建所有需要的目录
        for path in [img_train_path, img_val_path, label_train_path, label_val_path]:
            os.makedirs(path, exist_ok=True)
        
        # 复制文件到对应目录
        try:
            # 复制训练图像
            for file in self.train_img_files:
                shutil.copy2(file, img_train_path)
            
            # 复制测试图像
            for file in self.test_img_files:
                shutil.copy2(file, img_val_path)
            
            # 复制训练标签
            for file in self.train_label_files:
                shutil.copy2(file, label_train_path)
            
            # 复制测试标签
            for file in self.test_label_files:
                shutil.copy2(file, label_val_path)
            
            # 显示成功消息
            messagebox.showinfo(
                "成功", 
                f"Dataset 已成功创建在:\n{dataset_path}\n\n"
                f"目录结构:\n"
                f"  - 训练图像: {len(self.train_img_files)} 文件\n"
                f"  - 测试图像: {len(self.test_img_files)} 文件\n"
                f"  - 训练标签: {len(self.train_label_files)} 文件\n"
                f"  - 测试标签: {len(self.test_label_files)} 文件"
            )
            
            # 清空所有列表
            self.train_img_files.clear()
            self.test_img_files.clear()
            self.train_label_files.clear()
            self.test_label_files.clear()
            self.train_img_list.delete(0, tk.END)
            self.test_img_list.delete(0, tk.END)
            self.train_label_list.delete(0, tk.END)
            self.test_label_list.delete(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("错误", f"创建 dataset 时出错:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = YOLODatasetCreator(root)
    root.mainloop()
