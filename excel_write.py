from tkinter import *
from tkinter import messagebox
from openpyxl import load_workbook

def save():
    fn = "example.xlsx"
    wb = load_workbook(fn)
    ws = wb["Data"]
    data = [entry.get(), lbl["text"]]
    ws.append(data)
    wb.save(fn)
    wb.close()
    messagebox.showinfo("Сохранение", "Успешно сохранено")

root = Tk()
root.title("Тест")
root.geometry("200x200")
root.resizable(False, False)

entry = Entry(root)
entry.pack()

lbl = Label(root, text="Первый лейбл", font="Arial 15 bold")
lbl.pack()

btn = Button(root, text="Сохранить", font="Arial 15 bold", command=save)
btn.pack()

root.mainloop()