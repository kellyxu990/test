import tkinter as tk

from importlib_metadata import entry_points
root = tk.Tk()  # 修正Tk()的大小写，创建主窗口
root.title("计算器")  # 设置窗口标题为"计算器"
entry=tk.Entry(root)
entry.pack()
{{ entry2 = tk.Entry(root)
entry_points.pack() }}
root.mainloop()  # 启动主事件循环，无需赋值给root