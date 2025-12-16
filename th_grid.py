import tkinter as tk

root = tk.Tk()
root.title("Tkinter Grid")#標題
root.geometry("400x300")#視窗大小
root.resizable(False, False)# 不可調整大小


root.columnconfigure(1, weight=1)# 中間欄可伸縮
root.rowconfigure(0, weight=1)# 設定列可垂直伸縮


left = tk.Frame(root, bg="lightgreen", width=40)
# 左側欄 Frame，淺綠色(lightgreen)
left.grid(row=0, column=0, sticky="ns")
# 放在第0列第0欄，垂直方向填滿(ns 表示垂直填滿)


right = tk.Frame(root, bg="lightblue", width=40)
#右側欄 Frame，淺藍色(lightblue)
right.grid(row=0, column=2, sticky="ns")
 # 放在第0列第2欄，垂直方向填滿


center = tk.Frame(root)
center.grid(row=0, column=1, sticky="nsew")
# 放在第0列第1欄，nsew 表示全部填滿


center.rowconfigure(1, weight=1)
# 第 0 列(高度) weight=1 ,自動延展
center.columnconfigure(0, weight=1)
#第 0 欄 (左側) weight=1 ,中間容器有多餘水平空間時，會隨中間容器變寬自動延展


top = tk.Frame(center, bg="red", height=60)
# 上層 Frame，red，高度60
top.grid(row=0, column=0, sticky="ew")
#放在中間容器的第一列，水平填滿
top.grid_propagate(False)#高度固定


middle = tk.Frame(center, bg="yellow")#中層，yellow
middle.grid(row=1, column=0, sticky="nsew")# 填滿剩餘空間，會隨視窗伸縮


bottom = tk.Frame(center, bg="blue", height=30) 
# 下層 Frame，blue，高度30
bottom.grid(row=2, column=0, sticky="ew")
# 放在中間底部，水平填滿
bottom.grid_propagate(False)#高度固定



for i, text in enumerate(["left", "center", "Right"]):
    tk.Label(
        top,
        text=text,
        bg="white",
        fg="black"
    ).grid(row=0, column=i, sticky="n")# 同一列，不同欄，對齊北

top.columnconfigure((0, 1, 2), weight=1)
# 設定上層的三個欄位等比例分配空間

root.mainloop()# 等待處理事件保持視窗執行
