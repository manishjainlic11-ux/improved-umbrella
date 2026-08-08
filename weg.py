from tkinter import *

w = Tk()
w.geometry("300x400")

def q():
    txt.delete("1.0", "end")
    txt.insert("end", "Acc: " + e1.get() + "\nPIN: " + e2.get())

# Top Frame for Inputs
f1 = Frame(w, bd=3, relief="raised")
f1.place(x=10, y=10, width=280, height=100)

l1 = Label(f1, text="Acc:")
l1.pack()
e1 = Entry(f1)
e1.pack()

l2 = Label(f1, text="PIN:")
l2.pack()
e2 = Entry(f1, show="*")
e2.pack()

# Bottom Frame for Keypad
f2 = Frame(w, bd=2, relief="sunken")
f2.place(x=50, y=120, width=200, height=150)

def kp(n):
    e2.insert("end", str(n))

# Keypad Layout
r1 = [1, 2, 3]
r2 = [4, 5, 6]
r3 = [7, 8, 9]
r4 = ["", 0, "C"]
nums = [r1, r2, r3, r4]

for r in range(4):
    for c in range(3):
        v = nums[r][c]
        if v != "":
            if v == "C":
                # Fixed: Changed END to "end" string to prevent Tkinter index errors
                b = Button(f2, text=v, command=lambda: e2.delete(0, "end"))
            else:
                b = Button(f2, text=str(v), command=lambda x=v: kp(x))
            b.grid(row=r, column=c, sticky="nsew")

# Configure grid stretching
for i in range(4):
    f2.grid_rowconfigure(i, weight=1)
for j in range(3):
    f2.grid_columnconfigure(j, weight=1)

# Action Elements
btn = Button(w, text="Submit", command=q)
btn.place(x=110, y=280)

txt = Text(w, height=4, width=32)
txt.place(x=20, y=310)

w.mainloop()
