import tkinter as tk
from tkinter import ttk, messagebox
from ttkbootstrap import Style
import sqlite3
from datetime import datetime

# ===================== DATABASE =====================
DB_NAME = "flights.db"

def connect_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        flight_number TEXT NOT NULL,
        departure TEXT NOT NULL,
        destination TEXT NOT NULL,
        date TEXT NOT NULL,
        seat_number TEXT NOT NULL
    )
    """)
    conn.commit()
    return conn

# ===================== APP CLASS =====================
class FlightApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flight Reservation App")
        self.root.geometry("800x500")
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass
        self.style = Style(theme="superhero")
        self.frame = self.style.master
        self.conn = connect_db()
        self.cursor = self.conn.cursor()
        self.current_frame = None
        self.open_home()

    # ===================== CLEAR FRAME =====================
    def clear_frame(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

    # ===================== HOME =====================
    def open_home(self):
        self.clear_frame()
        tk.Label(self.frame, text="Welcome to Flight Reservation", font=("Arial", 24)).pack(pady=40)

        tk.Button(self.frame, text="Book Flight", width=20, command=self.open_booking).pack(pady=20)
        tk.Button(self.frame, text="View Reservations", width=20, command=self.open_reservations).pack(pady=20)

    # ===================== BOOKING =====================
    def open_booking(self):
        self.clear_frame()
        tk.Label(self.frame, text="Flight Booking Form", font=("Arial", 20)).pack(pady=20)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}
        for label in labels:
            tk.Label(self.frame, text=label).pack()
            entry = tk.Entry(self.frame, width=30)
            entry.pack(pady=5)
            self.entries[label] = entry

        tk.Button(self.frame, text="Submit", width=15, command=self.submit_booking).pack(pady=10)
        tk.Button(self.frame, text="Back to Home", width=15, command=self.open_home).pack(pady=10)

    def submit_booking(self):
        data = [self.entries[label].get().strip() for label in self.entries]
        if "" in data:
            messagebox.showerror("Error", "All fields are required!")
            return
        # Validate date
        try:
            datetime.strptime(data[4], "%Y-%m-%d")
        except:
            messagebox.showerror("Error", "Date must be YYYY-MM-DD format!")
            return

        self.cursor.execute("""
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        """, data)
        self.conn.commit()
        messagebox.showinfo("Success", "Reservation Added Successfully!")
        self.open_home()

    # ===================== RESERVATIONS =====================
    def open_reservations(self):
        self.clear_frame()
        tk.Label(self.frame, text="All Reservations", font=("Arial", 20)).pack(pady=10)

        columns = ("ID","Name","Flight","Departure","Destination","Date","Seat")
        self.tree = ttk.Treeview(self.frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(self.frame, text="Edit Reservation", width=20, command=self.edit_reservation).pack(pady=5)
        tk.Button(self.frame, text="Back to Home", width=20, command=self.open_home).pack(pady=5)

        self.load_data()

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.cursor.execute("SELECT * FROM reservations")
        for res in self.cursor.fetchall():
            self.tree.insert("", "end", values=res)

    # ===================== EDIT RESERVATION =====================
    def edit_reservation(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a reservation to edit!")
            return
        self.res_id = self.tree.item(selected[0])['values'][0]
        self.cursor.execute("SELECT * FROM reservations WHERE id=?", (self.res_id,))
        self.res = self.cursor.fetchone()
        self.open_edit()

    def open_edit(self):
        self.clear_frame()
        tk.Label(self.frame, text="Edit Reservation", font=("Arial", 20)).pack(pady=20)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.edit_entries = {}
        for i, label in enumerate(labels):
            tk.Label(self.frame, text=label).pack()
            entry = tk.Entry(self.frame, width=30)
            entry.insert(0, self.res[i+1])
            entry.pack(pady=5)
            self.edit_entries[label] = entry

        tk.Button(self.frame, text="Update", width=15, command=self.update_reservation).pack(pady=10)
        tk.Button(self.frame, text="Delete", width=15, command=self.delete_reservation).pack(pady=10)
        tk.Button(self.frame, text="Back to Home", width=15, command=self.open_home).pack(pady=10)

    def update_reservation(self):
        data = [self.edit_entries[label].get().strip() for label in self.edit_entries]
        if "" in data:
            messagebox.showerror("Error", "All fields are required!")
            return
        try:
            datetime.strptime(data[4], "%Y-%m-%d")
        except:
            messagebox.showerror("Error", "Date must be YYYY-MM-DD format!")
            return
        self.cursor.execute("""
            UPDATE reservations
            SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
            WHERE id=?
        """, (*data, self.res_id))
        self.conn.commit()
        messagebox.showinfo("Success", "Reservation Updated Successfully!")
        self.open_reservations()

    def delete_reservation(self):
        if messagebox.askyesno("Confirm", "Are you sure to delete this reservation?"):
            self.cursor.execute("DELETE FROM reservations WHERE id=?", (self.res_id,))
            self.conn.commit()
            messagebox.showinfo("Deleted", "Reservation Deleted!")
            self.open_reservations()

# ===================== RUN APP =====================
if __name__ == "__main__":
    root = tk.Tk()
    app = FlightApp(root)
    root.mainloop()
