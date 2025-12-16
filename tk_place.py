import tkinter as tk

root = tk.Tk()
root.title("Tkinter Place")#標題
root.geometry("400x300")#視窗大小
root.resizable(False, False)# 不可調整大小



left = tk.Frame(root, bg="lightgreen")# 左側欄 Frame，背景lightgreen
left.place(relx=0, rely=0, relwidth=0.1, relheight=1.0)
# relx, rely 是相對主視窗比例
# relwidth, relheight 是寬高比例


right = tk.Frame(root, bg="lightblue") # 右側欄 Frame，背景lightblue
right.place(relx=0.9, rely=0, relwidth=0.1, relheight=1.0)
#relx=0.9  從視窗90%開始，寬度10%，高度填滿


top = tk.Frame(root, bg="red")# 上層 Frame，背景red
top.place(relx=0.1, rely=0, relwidth=0.8, relheight=0.2)
## 水平方向從 10% ~ 90%，垂直方向高度20%

middle = tk.Frame(root, bg="yellow")# 中層 Frame，背景黃色
middle.place(relx=0.1, rely=0.2, relwidth=0.8, relheight=0.7)
# 水平方向，垂直方向從20%開始，高度70%


bottom = tk.Frame(root, bg="blue") # 下層 Frame，背景藍色
bottom.place(relx=0.1, rely=0.9, relwidth=0.8, relheight=0.1)
# 水平方向，垂直方向從90%開始，高度10%

tk.Label(top, text="left", bg="white").place(relx=0.1, rely=0, anchor="n")
tk.Label(top, text="center", bg="white").place(relx=0.45, rely=0, anchor="n")
tk.Label(top, text="Right", bg="white").place(relx=0.8, rely=0, anchor="n")
#relx 相對水平位置，anchor="n"(標籤北邊對齊)，靠上排列

root.mainloop()# 等待處理事件保持視窗執行
