import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk


class ImageCropper(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("批量图像裁剪工具")
        self.geometry("1000x700")
        self.minsize(700, 500)

        # --- 数据 ---
        self.file_list = []
        self.current_index = -1
        self.image = None
        self.tk_image = None
        self.scale = 1.0
        self.offset_x = 0
        self.offset_y = 0
        self.output_size = 1080  # 默认值

        # --- 顶部按钮 ---
        top = tk.Frame(self)
        top.pack(side=tk.TOP, anchor=tk.NW, fill=tk.X, padx=5, pady=5)

        tk.Button(top, text="打开图片 (Ctrl+N)", command=self.load_multiple_images).pack(side=tk.LEFT, padx=2)
        tk.Button(top, text="保存图片 (Ctrl+S)", command=self.save_and_next).pack(side=tk.LEFT, padx=2)
        tk.Label(top, text="输出大小:").pack(side=tk.LEFT, padx=(10, 2))
        self.size_entry = tk.Entry(top, width=6)
        self.size_entry.insert(0, str(self.output_size))
        self.size_entry.pack(side=tk.LEFT)

        # --- 左右对齐的主区域 ---
        main = tk.Frame(self)
        main.pack(fill=tk.BOTH, expand=True)

        # 列表
        self.listbox = tk.Listbox(main, width=25)
        self.listbox.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        self.listbox.bind("<<ListboxSelect>>", self.on_list_select)

        # 画布（与列表顶部对齐）
        self.canvas = tk.Canvas(main, bg="#f0f0f0", highlightthickness=0)
        self.canvas.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)

        # 行列权重，让画布随窗口变化
        main.grid_rowconfigure(0, weight=1)
        main.grid_columnconfigure(1, weight=1)

        # --- 默认空白画布占位 ---
        self.canvas.configure(bg="#ffffff")

        # --- 事件绑定 ---
        self.canvas.bind("<ButtonPress-1>", self.on_mouse_press)
        self.canvas.bind("<B1-Motion>", self.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.on_mouse_release)
        self.canvas.bind("<MouseWheel>", self.on_mouse_wheel)
        self.canvas.bind("<Button-4>", self.on_mouse_wheel)
        self.canvas.bind("<Button-5>", self.on_mouse_wheel)

        # 快捷键
        self.bind_all("<Control-n>", lambda e: self.load_multiple_images())
        self.bind_all("<Control-s>", lambda e: self.save_and_next())

        # 裁剪框
        self.start_x = self.start_y = self.end_x = self.end_y = 0
        self.rect = None

    # ---------------- 以下逻辑与之前一致 ----------------
    def load_multiple_images(self):
        paths = filedialog.askopenfilenames(
            title="选择图片",
            filetypes=[("图片文件", "*.png *.jpg *.jpeg *.bmp *.gif"), ("所有文件", "*.*")]
        )
        if not paths:
            return
        self.file_list = list(paths)
        self.populate_listbox()
        self.switch_to(0)

    def populate_listbox(self):
        self.listbox.delete(0, tk.END)
        for p in self.file_list:
            self.listbox.insert(tk.END, os.path.basename(p))

    def on_list_select(self, event):
        if not self.listbox.curselection():
            return
        self.switch_to(self.listbox.curselection()[0])

    def switch_to(self, idx):
        if idx < 0 or idx >= len(self.file_list):
            return
        self.current_index = idx
        self.listbox.selection_clear(0, tk.END)
        self.listbox.selection_set(idx)
        self.listbox.see(idx)
        self.image = Image.open(self.file_list[idx])
        self.scale = 1.0
        self.redraw_image()

    def redraw_image(self):
        if not self.image:
            return
        cvs_w = self.canvas.winfo_width()
        cvs_h = self.canvas.winfo_height()
        if cvs_w <= 1 or cvs_h <= 1:
            return
        img_w, img_h = self.image.size
        disp_w = int(img_w * self.scale)
        disp_h = int(img_h * self.scale)
        resized = self.image.resize((max(1, disp_w), max(1, disp_h)), Image.Resampling.LANCZOS)
        self.tk_image = ImageTk.PhotoImage(resized)
        self.offset_x = (cvs_w - disp_w) // 2
        self.offset_y = (cvs_h - disp_h) // 2
        self.canvas.delete("all")
        self.canvas.create_image(self.offset_x, self.offset_y, anchor=tk.NW, image=self.tk_image)
        if self.rect:
            self.canvas.create_rectangle(
                self.start_x, self.start_y, self.end_x, self.end_y,
                outline="red", width=2, tags="rect"
            )

    def on_mouse_press(self, event):
        self.start_x, self.start_y = event.x, event.y
        self.canvas.delete("rect")
        self.rect = self.canvas.create_rectangle(
            self.start_x, self.start_y, self.start_x, self.start_y,
            outline="red", width=2, tags="rect"
        )

    def on_mouse_move(self, event):
        self.end_x, self.end_y = event.x, event.y
        self.canvas.coords("rect", self.start_x, self.start_y, self.end_x, self.end_y)

    def on_mouse_release(self, event):
        self.end_x, self.end_y = event.x, event.y

    def on_mouse_wheel(self, event):
        if not self.image:
            return
        delta = 1 if event.num == 4 else -1 if event.num == 5 else event.delta
        factor = 1.1 if delta > 0 else 0.9
        mx, my = event.x, event.y
        img_mx = (mx - self.offset_x) / self.scale
        img_my = (my - self.offset_y) / self.scale
        new_scale = min(max(self.scale * factor, 0.1), 10)
        self.scale = new_scale
        self.redraw_image()
        new_offset_x = mx - img_mx * self.scale
        new_offset_y = my - img_my * self.scale
        self.offset_x = int(new_offset_x)
        self.offset_y = int(new_offset_y)

    def save_and_next(self):
        if not self.image:
            messagebox.showerror("错误", "没有可保存的图片！")
            return
        try:
            out_size = int(self.size_entry.get())
            if out_size <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("错误", "请输入正整数！")
            return

        left = min(self.start_x, self.end_x)
        upper = min(self.start_y, self.end_y)
        right = max(self.start_x, self.end_x)
        lower = max(self.start_y, self.end_y)
        if not (left < right and upper < lower):
            messagebox.showerror("错误", "请先框选有效区域！")
            return

        cvs_w = self.canvas.winfo_width()
        cvs_h = self.canvas.winfo_height()
        img_w, img_h = self.image.size
        scale = self.scale
        offset_x = self.offset_x
        offset_y = self.offset_y

        real_left = int((left - offset_x) / scale)
        real_upper = int((upper - offset_y) / scale)
        real_right = int((right - offset_x) / scale)
        real_lower = int((lower - offset_y) / scale)

        cropped = self.image.crop((real_left, real_upper, real_right, real_lower))
        crop_w, crop_h = cropped.size
        ratio = min(out_size / crop_w, out_size / crop_h)
        new_crop_w = int(crop_w * ratio)
        new_crop_h = int(crop_h * ratio)
        resized = cropped.resize((new_crop_w, new_crop_h), Image.Resampling.LANCZOS)

        out_img = Image.new("RGBA", (out_size, out_size), (0, 0, 0, 0))
        offset_x = (out_size - new_crop_w) // 2
        offset_y = (out_size - new_crop_h) // 2
        out_img.paste(resized, (offset_x, offset_y))

        base_name = os.path.splitext(os.path.basename(self.file_list[self.current_index]))[0]
        default_name = f"{base_name}_finish.png"
        save_path = filedialog.asksaveasfilename(
            title="保存图片",
            defaultextension=".png",
            filetypes=[("PNG files", "*.png")],
            initialfile=default_name
        )
        if save_path:
            out_img.save(save_path)
            if self.current_index < len(self.file_list) - 1:
                self.switch_to(self.current_index + 1)
            else:
                messagebox.showinfo("完成", "已保存最后一张！")


if __name__ == "__main__":
    ImageCropper().mainloop()
