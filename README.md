# prepare_yolo
# 🧰 Python 小工具合集

> 一个不断扩充的用于yolo训练的 Python GUI / CLI 实用脚本仓库，开箱即用，持续更新。
>
> 目前所有的代码都可以直接下载py一键运行

---

## 📜 脚本清单

### 1. 图像裁剪工具 (`image clipping.py`)

- **功能**  
  可视化框选 → 批量裁剪 → 统一输出尺寸（默认 1080×1080），支持 PNG/JPG/BMP。
- TL;DR: 框选原始图片主体并输出设定尺寸的图片，便于后续标注使用

---

### 2. YOLO 数据集创建助手 (`yolo dataset folder.py`)

- **功能**  
  图形界面选择训练/测试图片与标签 → 自动生成 YOLO 标准目录结构（`images/train`, `labels/val` …）
- TL;DR: 我的建议是你可以手动建立训练文件夹

---

## ⚙️ 公共依赖

| 包      | 用途                        |
| ------- | --------------------------- |
| Pillow  | 图像处理                    |
| tkinter | GUI（标准库，无需额外安装） |

---

   ```
   feat: add <脚本描述>
   docs: update README for <脚本名>
   ```

---

## 📄 License

MIT © [chenxuevan](https://github.com/<chenxuevan>)


