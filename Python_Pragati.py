import tkinter as tk
from tkinter import messagebox, Toplevel, Label, Button, ttk

# ---------------- FOOD MENUS ----------------
veg_prices = {
    "Paneer Butter Masala": 90,
    "Dal Tadka": 60,
    "Veg Biryani": 80,
    "Aloo Gobi": 55,
    "Mix Veg Curry": 70
}

nonveg_prices = {
    "Butter Chicken": 120,
    "Mutton Curry": 150,
    "Fish Fry": 130,
    "Egg Curry": 90,
    "Chicken 65": 110
}

continental_prices = {
    "Pasta Alfredo": 140,
    "Cheese Pizza": 180,
    "Garlic Bread": 90,
    "Veg Burger": 120,
    "Grilled Sandwich": 100
}

dessert_prices = {
    "Gulab Jamun": 40,
    "Rasmalai": 60,
    "Brownie": 70,
    "Cheesecake": 90,
    "Ice Cream": 50
}

shake_prices = {
    "Chocolate Shake": 70,
    "Oreo Shake": 80,
    "Strawberry Shake": 75,
    "Vanilla Shake": 65,
    "Cold Coffee": 60
}

beverages_prices = {
    "Tea": 20,
    "Coffee": 25,
    "Green Tea": 30,
    "Lemon Juice": 40,
    "Soft Drink": 45
}


# ---------------- APP CLASS ----------------
class FoodOrderingApp:
    def _init_(self, root):
        self.root = root
        self.root.title("🍽 Hotel Royal Plaza - Food Ordering System 🍛")
        self.root.geometry("950x800")
        self.root.config(bg="#E3F2FD")

        self.total_bill = 0.0
        self.order_details = []

        # Scrollable Canvas
        main_frame = tk.Frame(self.root, bg="#E3F2FD")
        main_frame.pack(fill="both", expand=1)

        canvas = tk.Canvas(main_frame, bg="#E3F2FD", highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=1)

        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        self.scrollable_frame = tk.Frame(canvas, bg="#E3F2FD")
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        # Header
        Label(self.scrollable_frame, text="✨ HOTEL ROYAL PLAZA ✨",
              font=("Times New Roman", 22, "bold"),
              bg="#0D47A1", fg="white", pady=10).pack(fill="x", pady=(0, 10))

        Label(self.scrollable_frame, text="Enjoy Delicious Food with Royal Taste 👑",
              font=("Georgia", 11, "italic"), bg="#E3F2FD", fg="#1A237E").pack(pady=(0, 12))

        # MENU BOXES
        self.create_menu_box("🥗 Veg Menu", veg_prices, "#E8F5E9")
        self.create_menu_box("🍗 Non-Veg Menu", nonveg_prices, "#FFEBEE")
        self.create_menu_box("🍕 Continental", continental_prices, "#FFF3E0")
        self.create_menu_box("🍰 Desserts", dessert_prices, "#F3E5F5")
        self.create_menu_box("🥤 Shakes", shake_prices, "#E1F5FE")
        self.create_menu_box("☕ Beverages", beverages_prices, "#FBE9E7")

        # Bill Button
        tk.Button(self.scrollable_frame, text="💰 Generate Bill 💰",
                  font=("Arial", 14, "bold"), bg="#43A047", fg="white",
                  activebackground="#2E7D32", relief="raised", bd=4,
                  padx=15, pady=8, command=self.show_bill).pack(pady=20)

        # Footer
        Label(self.scrollable_frame, text="Thank you for visiting Royal Plaza! 💖",
              font=("Verdana", 10, "italic"), bg="#E3F2FD", fg="#0D47A1").pack(side="bottom", pady=10)

    # ---------------- MENU BOX FUNCTION ----------------
    def create_menu_box(self, title, menu_dict, color):
        box = tk.LabelFrame(self.scrollable_frame, text=title, font=("Arial", 13, "bold"),
                            padx=12, pady=10, bg=color, fg="#1A237E", relief="ridge", bd=2)
        box.pack(fill="x", padx=25, pady=8)

        for dish, price in menu_dict.items():
            row = tk.Frame(box, bg=color)
            row.pack(fill="x", pady=2)

            lbl = tk.Label(row, text=f"{dish:<20} ₹{price}",
                           font=("Arial", 10, "bold"), bg=color, fg="#1A237E")
            lbl.pack(side="left")

            tk.Label(row, text="Qty:", bg=color, font=("Arial", 9)).pack(side="left", padx=4)
            qty_entry = tk.Entry(row, width=4, font=("Arial", 9))
            qty_entry.pack(side="left")

            tk.Button(row, text="Add", font=("Arial", 9, "bold"),
                      bg="#0288D1", fg="white", activebackground="#0277BD",
                      relief="raised", command=lambda d=dish, q=qty_entry, p=price: self.add_item(d, q, p)
                      ).pack(side="right", padx=5)

    # ---------------- ADD ITEM FUNCTION ----------------
    def add_item(self, dish, qty_entry, price):
        try:
            qty = int(qty_entry.get())
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Quantity ❌", "Please enter a valid quantity.")
            return

        self.total_bill += qty * price
        self.order_details.append(f"{dish} × {qty} = ₹{qty * price}")
        messagebox.showinfo("Item Added ✅", f"{dish} × {qty} added to your order!")
        qty_entry.delete(0, tk.END)

    # ---------------- SHOW BILL FUNCTION ----------------
    def show_bill(self):
        if self.total_bill == 0:
            messagebox.showwarning("No Items Selected ⚠", "Please add items before viewing the bill.")
            return

        bill_window = Toplevel(self.root)
        bill_window.title("🧾 Bill Summary")
        bill_window.geometry("450x550")
        bill_window.config(bg="#FFF8E1")

        Label(bill_window, text="🍽 Hotel Royal Plaza 🍽",
              font=("Times New Roman", 20, "bold"),
              bg="#FFB300", fg="white", pady=10).pack(fill="x")

        Label(bill_window, text="\nYour Order Summary\n", font=("Arial", 13, "bold"),
              bg="#FFF8E1", fg="#BF360C").pack()

        for item in self.order_details:
            Label(bill_window, text=item, font=("Consolas", 10),
                  bg="#FFF8E1", fg="#3E2723").pack(anchor="w", padx=35)

        Label(bill_window, text="\n-----------------------------",
              font=("Arial", 10), bg="#FFF8E1").pack()

        Label(bill_window, text=f"💰 Total Amount: ₹{self.total_bill:.2f}",
              font=("Arial", 12, "bold"), bg="#FFF8E1", fg="#1B5E20").pack()

        Label(bill_window, text="\nThank you for dining with us! 😊",
              font=("Georgia", 11, "italic"), bg="#FFF8E1", fg="#E65100").pack(pady=10)

        Button(bill_window, text="Close", font=("Arial", 10, "bold"),
               bg="#E53935", fg="white", command=bill_window.destroy).pack(pady=8)


# ---------------- MAIN ----------------
if _name_ == "_main_":
    root = tk.Tk()
    app = FoodOrderingApp(root)
    root.mainloop()