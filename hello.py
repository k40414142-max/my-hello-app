import tkinter as tk
from tkinter import messagebox

# 버튼을 눌렀을 때 실행될 함수(기능)
def say_hello():
    name = entry.get() # 입력창에서 이름을 가져옴
    if name:
        messagebox.showinfo("인사", f"안녕하세요 {name}님!")
    else:
        messagebox.showwarning("경고", "이름을 입력해주세요!")

# 1. 메인 창 만들기에용
root = tk.Tk()
root.title("나의 첫 인사 앱")
root.geometry("300x200") # 창 크기 설정

# 2. 설명 글자(레이블)
label = tk.Label(root, text="이름을 입력하세요", pady=20)
label.pack()

# 3. 이름을 입력하는 칸(엔트리)
entry = tk.Entry(root)
entry.pack()

# 4. 인사하기 버튼
button = tk.Button(root, text="인사하기", command=say_hello)
button.pack(pady=20)

# 앱 실행 (창이 닫힐 때까지 계속 돌아감)
root.mainloop()