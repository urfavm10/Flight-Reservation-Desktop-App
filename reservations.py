import tkinter as tk
from tkinter import ttk, messagebox
from ttkbootstrap import Style
from database import connect_db
import subprocess
import sys

def open_reservations():
    conn = connect_db()
    cursor = conn.cursor()

    root = tk.Tk()
    root.title("Reservations List")
    root.geometry("800x500")
    root.iconbitmap("icon.ico")
    style = Style(theme="superhero")
    frame = style.master

    tk.Label(frame, text="All Reservations", font=("Arial", 18)).pack(pady=10)

    columns = ("ID","Name","Flight","Departure","Destination","Date","Seat")
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=100, anchor="center")
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def load_data():
        for row in tree.get_children():
            tree.delete(row)
        try:
            cursor.execute("SELECT * FROM reservations")
            for res in cursor.fetchall():
                tree.insert("", "end", values=res)
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def edit():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a reservation to edit!")
            return
        res_id = tree.item(selected[0])['values'][0]
        root.destroy()
        subprocess.run([sys.executable, "edit_reservation.py", str(res_id)])

    tk.Button(frame, text="Edit Reservation", command=edit, width=20).pack(pady=5)
    tk.Button(frame, text="Back to Home", command=lambda: [root.destroy(), subprocess.run([sys.executable, "home.py"])], width=20).pack(pady=5)

    load_data()
    root.mainloop()

if __name__ == "__main__":
    open_reservations()
