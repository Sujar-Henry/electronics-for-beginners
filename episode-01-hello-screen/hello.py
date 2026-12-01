import tkinter as tk

w = tk.Tk()
w.configure(bg="black")
w.attributes("-fullscreen", True)

tk.Label(w, text="Hello, Sujar!",
         font=("Arial", 60),
         fg="white", bg="black").pack(expand=True)

w.bind("<Escape>", lambda e: w.destroy())
w.mainloop()
