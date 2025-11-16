import tkinter as tk
from ttkbootstrap import Style
import subprocess
import sys

def open_home():
    root = tk.Tk()
    root.title("Flight Reservation App")
    root.geometry("600x400")
    root.iconbitmap("icon.ico")
    style = Style(theme="superhero")
    frame = style.master

    tk.Label(frame, text="Welcome to Flight Reservation", font=("Arial", 20)).pack(pady=40)

    tk.Button(frame, text="Book Flight",
              command=lambda: [root.destroy(), subprocess.run([sys.executable, "booking.py"])],
              width=20).pack(pady=20)
    tk.Button(frame, text="View Reservations",
              command=lambda: [root.destroy(), subprocess.run([sys.executable, "reservations.py"])],
              width=20).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    open_home()
