import tkinter as tk
from tkinter import messagebox
from ttkbootstrap import Style
from database import connect_db
import sys
import subprocess

def open_edit(res_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations WHERE id=?", (res_id,))
    res = cursor.fetchone()
    if not res:
        messagebox.showerror("Error", "Reservation not found!")
        subprocess.run([sys.executable, "reservations.py"])
        return

    root = tk.Tk()
    root.title("Edit Reservation")
    root.geometry("600x500")
    root.iconbitmap("icon.ico")
    style = Style(theme="superhero")
    frame = style.master

    tk.Label(frame, text="Edit Reservation", font=("Arial", 18)).pack(pady=20)

    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
    entries = {}
    for i, label in enumerate(labels):
        tk.Label(frame, text=label).pack()
        entry = tk.Entry(frame, width=30)
        entry.insert(0, res[i+1])
        entry.pack()
        entries[label] = entry

    def update():
        data = [entries[label].get() for label in labels]
        if "" in data:
            messagebox.showerror("Error", "All fields are required!")
            return
        cursor.execute("""
            UPDATE reservations
            SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
            WHERE id=?
        """, (*data, res_id))
        conn.commit()
        messagebox.showinfo("Success", "Reservation Updated Successfully!")
        root.destroy()
        subprocess.run([sys.executable, "reservations.py"])

    def delete():
        if messagebox.askyesno("Confirm", "Are you sure to delete this reservation?"):
            cursor.execute("DELETE FROM reservations WHERE id=?", (res_id,))
            conn.commit()
            messagebox.showinfo("Deleted", "Reservation Deleted!")
            root.destroy()
            subprocess.run([sys.executable, "reservations.py"])

    tk.Button(frame, text="Update", command=update, width=15).pack(pady=10)
    tk.Button(frame, text="Delete", command=delete, width=15).pack(pady=10)
    tk.Button(frame, text="Back to Home", command=lambda: [root.destroy(), subprocess.run([sys.executable, "home.py"])]).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        open_edit(int(sys.argv[1]))
