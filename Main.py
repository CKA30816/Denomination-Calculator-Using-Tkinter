from tkinter import *

def calculate_notes():
    amount = int(entry_amount.get())

    notes_2000 = amount // 2000
    amount = amount % 2000

    notes_500 = amount // 500
    amount = amount % 500

    notes_100 = amount // 100

    label_2000_result.config(text=str(notes_2000))
    label_500_result.config(text=str(notes_500))
    label_100_result.config(text=str(notes_100))


# Create window
root = Tk()
root.title("Denomination Calculator")
root.geometry("300x250")

# Amount input
label_amount = Label(root, text="Enter Amount:")
label_amount.pack()

entry_amount = Entry(root)
entry_amount.pack()

# Calculate button
btn_calculate = Button(root, text="Calculate", command=calculate_notes)
btn_calculate.pack(pady=10)

# Result labels
label_2000 = Label(root, text="2000 Notes:")
label_2000.pack()
label_2000_result = Label(root, text="0")
label_2000_result.pack()

label_500 = Label(root, text="500 Notes:")
label_500.pack()
label_500_result = Label(root, text="0")
label_500_result.pack()

label_100 = Label(root, text="100 Notes:")
label_100.pack()
label_100_result = Label(root, text="0")
label_100_result.pack()

root.mainloop()