import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime

# ---------------- ATM APP ---------------- #

class ATMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern ATM")
        self.root.geometry("700x500")
        self.root.configure(bg="#3477D5")

        # Account Data
        self.correct_pin = "1234"
        self.account_number = "9876543210"
        self.balance = 5000
        self.card_inserted = False
        self.entered_pin = ""
        self.transactions = []

        self.show_card_screen()

    # ---------------- UTILITIES ---------------- #

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def add_transaction(self, text):
        timestamp = datetime.now().strftime("%d-%m-%Y %H:%M")
        self.transactions.append(f"{timestamp} - {text}")

    # ---------------- CARD SCREEN ---------------- #

    def show_card_screen(self):
        self.clear_window()

        tk.Label(
            self.root,
            text="ATM MACHINE",
            bg="#1e1e1e",
            fg="cyan",
            font=("Arial", 24, "bold")
        ).pack(pady=50)

        tk.Label(
            self.root,
            text="Insert Your Card",
            bg="#1e1e1e",
            fg="white",
            font=("Arial", 16)
        ).pack()

        tk.Button(
            self.root,
            text="Insert Card",
            bg="#00a86b",
            fg="white",
            font=("Arial", 14),
            command=self.insert_card
        ).pack(pady=20)

    def insert_card(self):
        self.card_inserted = True
        self.show_login_screen()

    # ---------------- LOGIN ---------------- #

    def show_login_screen(self):
        self.clear_window()

        tk.Label(
            self.root,
            text="ENTER PIN",
            bg="#1e1e1e",
            fg="white",
            font=("Arial", 20)
        ).pack(pady=20)

        self.pin_display = tk.Entry(
            self.root,
            show="*",
            font=("Arial", 20),
            justify="center",
            width=10
        )
        self.pin_display.pack(pady=10)

        keypad_frame = tk.Frame(self.root, bg="#1e1e1e")
        keypad_frame.pack()

        buttons = [
            "1", "2", "3",
            "4", "5", "6",
            "7", "8", "9",
            "C", "0", "OK"
        ]

        row = 0
        col = 0

        for text in buttons:
            tk.Button(
                keypad_frame,
                text=text,
                width=6,
                height=2,
                bg="#333333",
                fg="white",
                font=("Arial", 12),
                command=lambda t=text: self.keypad_press(t)
            ).grid(row=row, column=col, padx=5, pady=5)

            col += 1
            if col > 2:
                col = 0
                row += 1

    def keypad_press(self, value):
        if value == "C":
            self.entered_pin = ""

        elif value == "OK":
            if self.entered_pin == self.correct_pin:
                self.show_dashboard()
            else:
                messagebox.showerror("Error", "Invalid PIN")
                self.entered_pin = ""

        else:
            if len(self.entered_pin) < 4:
                self.entered_pin += value

        self.pin_display.delete(0, tk.END)
        self.pin_display.insert(0, self.entered_pin)

    # ---------------- DASHBOARD ---------------- #

    def show_dashboard(self):
        self.clear_window()

        tk.Label(
            self.root,
            text="ATM DASHBOARD",
            bg="#1e1e1e",
            fg="cyan",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        tk.Label(
            self.root,
            text=f"Account No: {self.account_number}",
            bg="#1e1e1e",
            fg="white",
            font=("Arial", 12)
        ).pack()

        btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        btn_frame.pack(pady=20)

        buttons = [
            ("Balance", self.show_balance),
            ("Deposit", self.deposit),
            ("Withdraw", self.withdraw),
            ("Transfer", self.transfer),
            ("Mini Statement", self.mini_statement),
            ("Eject Card", self.eject_card)
        ]

        for i, (text, cmd) in enumerate(buttons):
            tk.Button(
                btn_frame,
                text=text,
                command=cmd,
                width=18,
                height=2,
                bg="#2d2d2d",
                fg="white"
            ).grid(row=i//2, column=i%2, padx=10, pady=10)

    # ---------------- ATM FUNCTIONS ---------------- #

    def show_balance(self):
        messagebox.showinfo(
            "Balance",
            f"Current Balance: ₹{self.balance:.2f}"
        )

    def deposit(self):
        amount = simpledialog.askfloat("Deposit", "Enter amount:")

        if amount and amount > 0:
            self.balance += amount
            self.add_transaction(f"Deposited ₹{amount}")
            messagebox.showinfo("Success", "Deposit successful")

    def withdraw(self):
        amount = simpledialog.askfloat("Withdraw", "Enter amount:")

        if amount and amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                self.add_transaction(f"Withdrawn ₹{amount}")
                messagebox.showinfo("Success", "Withdrawal successful")
            else:
                messagebox.showwarning(
                    "Warning",
                    "Insufficient Balance"
                )

    def transfer(self):
        target = simpledialog.askstring(
            "Transfer",
            "Target Account Number:"
        )

        amount = simpledialog.askfloat(
            "Transfer",
            "Amount:"
        )

        if target and amount:
            if amount <= self.balance:
                self.balance -= amount
                self.add_transaction(
                    f"Transferred ₹{amount} to {target}"
                )

                messagebox.showinfo(
                    "Success",
                    "Transfer completed"
                )
            else:
                messagebox.showerror(
                    "Error",
                    "Insufficient balance"
                )

    def mini_statement(self):
        statement_window = tk.Toplevel(self.root)
        statement_window.title("Mini Statement")
        statement_window.geometry("500x300")
        statement_window.configure(bg="#1e1e1e")

        tk.Label(
            statement_window,
            text="Mini Statement",
            bg="#1e1e1e",
            fg="cyan",
            font=("Arial", 16)
        ).pack(pady=10)

        text_box = tk.Text(
            statement_window,
            bg="#2d2d2d",
            fg="white"
        )
        text_box.pack(fill="both", expand=True, padx=10, pady=10)

        if not self.transactions:
            text_box.insert("end", "No transactions available.")
        else:
            for tx in self.transactions[-10:]:
                text_box.insert("end", tx + "\n")

    def eject_card(self):
        self.card_inserted = False
        self.entered_pin = ""
        messagebox.showinfo("ATM", "Card Ejected")
        self.show_card_screen()


# ---------------- RUN ---------------- #

root = tk.Tk()
app = ATMApp(root)
root.mainloop()