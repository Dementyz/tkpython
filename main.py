import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Все виджеты")
root.geometry("450x550")

menu = tk.Menu(root)
menu.add_command(label="Выход", command=root.quit)
root.config(menu=menu)

nb = ttk.Notebook(root)
nb.pack(fill="both", expand=True, padx=5, pady=5)

tab1 = tk.Frame(nb)
tab2 = tk.Frame(nb)
tab3 = tk.Frame(nb)

nb.add(tab1, text="Ввод")
nb.add(tab2, text="Списки")
nb.add(tab3, text="Графика")

lf = tk.LabelFrame(tab1, text="Форма")
lf.pack(padx=10, pady=10, fill="x")

tk.Label(lf, text="Текст:").pack()
tk.Entry(lf).pack(pady=5)

tk.Button(lf, text="Открыть окно", command=lambda: tk.Toplevel(root)).pack(pady=5)
tk.Button(lf, text="Кнопка").pack()

tk.Checkbutton(lf, text="Флажок").pack()

r_var = tk.IntVar(value=1)
tk.Radiobutton(lf, text="Да", variable=r_var, value=1).pack()
tk.Radiobutton(lf, text="Нет", variable=r_var, value=2).pack()

tk.Scale(lf, from_=0, to=100, orient="horizontal").pack()
tk.Spinbox(lf, from_=0, to=10).pack()

f2 = tk.Frame(tab2)
f2.pack(pady=20)

lb = tk.Listbox(f2, height=5)
lb.pack(side="left")
lb.insert(tk.END, "1", "2", "3")
sb = tk.Scrollbar(f2, command=lb.yview)
sb.pack(side="right", fill="y")
lb.config(yscrollcommand=sb.set)

tk.Label(tab2, text="Выбор:").pack()
ttk.Combobox(tab2, values=["1", "2", "3"]).pack()

canvas = tk.Canvas(tab3, width=200, height=100, bg="white")
canvas.pack(pady=10)
canvas.create_line(10, 10, 190, 90)

ttk.Progressbar(tab3, length=200).pack(pady=10)

tree = ttk.Treeview(tab3, columns=("A", "B"), show="headings", height=3)
tree.heading("A", text="A")
tree.heading("B", text="B")
tree.insert("", tk.END, values=("1", "2"))
tree.pack(pady=10)

root.mainloop()