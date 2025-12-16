import tkinter as tk

root = tk.Tk()
root.title("Tkinter Pack")#標題
root.geometry("400x300")#視窗大小
root.resizable(False, False)# 不可調整大小


left = tk.Frame(root, bg="lightgreen", width=40)
#建立一個左側欄，背景(bg)為lightgreen，寬度40
left.pack(side="left", fill="y") 
#左側欄放置在視窗左邊，並填滿整個垂直y方向


right = tk.Frame(root, bg="lightblue", width=40)
# 建立右側欄，背景lightblue，寬度40
right.pack(side="right", fill="y")
 #放置右側欄，並垂直方向填滿


center = tk.Frame(root)
# 建立中間容器 Frame，放置上、中、下區塊
center.pack(fill="both", expand=True)
#垂直方向填滿，expand=True 表示 Frame 可以佔用額外的空間


top = tk.Frame(center, bg="red", height=60)
# 在中間容器中建立上層，背景red，高度60
top.pack(side="top", fill="x")#填滿水平方向
# 填滿水平方向
top.pack_propagate(False)# 不自動調整大小


bottom = tk.Frame(center, bg="blue", height=30)  
# 在中間容器建立下層，背景blue，高度30
bottom.pack(side="bottom", fill="x") #填滿水平方向
bottom.pack_propagate(False)# 停止自動縮放


middle = tk.Frame(center, bg="yellow")# 建立中層 Frame，背景yellow
middle.pack(fill="both", expand=True)# 填滿剩餘空間，隨視窗擴展


for text in ["left", "center", "Right"]:
    tk.Label(
        top,
        text=text,  # 標籤文字
        bg="white", # 標籤背景白色
        fg="black"  # 標籤文字顏色黑色
    ).pack(side="left", expand=True, anchor="n")
    #標籤依序向左排列，水平填滿等分空間，並靠上對齊

root.mainloop()# 等待處理事件保持視窗執行
