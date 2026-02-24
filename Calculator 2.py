import tkinter as tk

calculation = ""
def add_to_calculation(symbol):
    pass
def evaluation_to_calculation():
    pass
def clear_field():
    pass

root = tk.Tk()
root.title("Canlas_Calculator")
root.geometry("300x275")

text_result = tk.Text(root, height=2, width=16, font=("Times New Roman", 24))
text_result.grid(columnspan=5)
root.mainloop()