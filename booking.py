import tkinter as tk
from tkinter import messagebox
from ttkbootstrap import Style
from database import connect_db
import subprocess
import sys

def open_booking():
    conn = connect_db()
    cursor = conn.cursor()
    root = tk.Tk()
    root.title("Book Flight")
    root.geometry("600x500")
    root.iconbitmap("icon.ico")
    style = Style(theme="superhero")
    frame = style.master

    tk.Label(frame, text="Flight Booking Form", font=("Arial", 18)).pack(pady=20)

    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
    entries = {}
    for label in labels:
        tk.Label(frame, text=label).pack()
        entry = tk.Entry(frame, width=30)
        entry.pack()
        entries[label] = entry

    def submit():
        data = [entries[label].get() for label in labels]
        if "" in data:
            messagebox.showerror("Error", "All fields are required!")
            return
        cursor.execute("""
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        """, data)
        conn.commit()
        messagebox.showinfo("Success", "Reservation Added Successfully!")
        root.destroy()
        subprocess.run([sys.executable, "home.py"])

    tk.Button(frame, text="Submit", command=submit, width=15).pack(pady=20)
    tk.Button(frame, text="Back to Home", command=lambda: [root.destroy(), subprocess.run([sys.executable, "home.py"])]).pack()
    root.mainloop()

if __name__ == "__main__":
    open_booking()
