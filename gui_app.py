import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

# ================= CONFIG =================
CSV_FILE = "finance_data.csv"
DATE_FORMAT = "%d-%m-%Y"
CURRENT_VIEW = "ALL"

USER_NAME = "Mahek"   # 👈 your name here

# 🌸 Soft diary theme
BG = "#FAF7FB"
CARD = "#FFFFFF"
PRIMARY = "#C084FC"
DANGER = "#EF4444"
TEXT = "#1F2937"
MUTED = "#6B7280"
BORDER = "#EDE9FE"


# ================= DATA HELPERS =================
def load_df():
    try:
        return pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        return pd.DataFrame(columns=["date", "amount", "category", "description"])


def save_df(df):
    df.to_csv(CSV_FILE, index=False)


def load_categories():
    df = load_df()
    return sorted(df["category"].dropna().unique().tolist())


# ================= LOGIC =================
def add_transaction():
    try:
        amount = float(amount_entry.get())
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Oops 🌸", "Please enter a valid amount.")
        return

    category = category_entry.get().strip()
    if not category:
        messagebox.showerror("Missing 💭", "Please enter a category.")
        return

    df = load_df()
    df.loc[len(df)] = {
        "date": datetime.today().strftime(DATE_FORMAT),
        "amount": amount,
        "category": category,
        "description": desc_entry.get(),
    }
    save_df(df)

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)

    refresh_ui()
    messagebox.showinfo("Saved ✨", "Added to your finance diary!")


def delete_transaction():
    selected = tree.selection()
    if not selected:
        return

    if not messagebox.askyesno("Confirm 💔", "Delete this diary entry?"):
        return

    index = int(tree.item(selected[0])["tags"][0])
    df = load_df().drop(index).reset_index(drop=True)
    save_df(df)
    refresh_ui()
    delete_btn.state(["disabled"])


def set_view(view):
    global CURRENT_VIEW
    CURRENT_VIEW = view
    load_transactions()
    update_summary()


def load_transactions():
    tree.delete(*tree.get_children())
    df = load_df()
    if df.empty:
        return

    df["date"] = pd.to_datetime(df["date"], format=DATE_FORMAT)
    today = pd.Timestamp.today().normalize()

    if CURRENT_VIEW == "WEEK":
        df = df[df["date"] >= today - pd.Timedelta(days=7)]
    elif CURRENT_VIEW == "MONTH":
        df = df[(df["date"].dt.month == today.month) & (df["date"].dt.year == today.year)]

    df = df.sort_values(by="date", ascending=False)

    for idx, row in df.iterrows():
        tree.insert(
            "",
            tk.END,
            values=(
                row["date"].strftime(DATE_FORMAT),
                row["category"],
                f"₹{row['amount']:.2f}",
                row["description"],
            ),
            tags=(idx,),
        )


def update_summary():
    df = load_df()
    if df.empty:
        total_label.config(text="₹0")
        top_category_label.config(text="—")
        return

    df["date"] = pd.to_datetime(df["date"], format=DATE_FORMAT)
    month_df = df[df["date"].dt.month == datetime.today().month]

    total_label.config(text=f"₹{month_df['amount'].sum():.0f}")
    top_category_label.config(
        text=month_df.groupby("category")["amount"].sum().idxmax()
        if not month_df.empty else "—"
    )


def show_plot():
    df = load_df()
    if df.empty:
        messagebox.showinfo("Nothing yet 🌙", "Add entries to see your spending trend.")
        return

    df["date"] = pd.to_datetime(df["date"], format=DATE_FORMAT)
    df.set_index("date", inplace=True)
    daily = df.resample("D")["amount"].sum()

    plt.figure(figsize=(9, 4))
    plt.plot(daily.index, daily.values, linewidth=2, color="#C084FC")
    plt.title("Your Spending Story ✨")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def on_row_select(event):
    delete_btn.state(["!disabled"])


def refresh_ui():
    load_transactions()
    update_summary()
    category_dropdown["values"] = load_categories()


# ================= UI =================
root = tk.Tk()
root.title("FinanceFlow ✿")
root.geometry("1000x700")
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background=BG, foreground=TEXT)
style.configure("Header.TLabel", font=("Segoe UI", 22, "bold"))
style.configure("Muted.TLabel", foreground=MUTED)
style.configure("Primary.TButton", background=PRIMARY, foreground="white")
style.configure("Danger.TButton", background=DANGER, foreground="white")
style.map("Primary.TButton", background=[("active", "#A855F7")])


# -------- TOP --------
top = tk.Frame(root, bg=BG)
top.pack(fill="x", padx=30, pady=20)

# ---- FORM CARD ----
form = tk.Frame(top, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
form.pack(side="left", fill="both", expand=True, padx=(0, 20))

ttk.Label(
    form,
    text=f"📔 {USER_NAME}’s Finance Diary",
    style="Header.TLabel"
).pack(anchor="w", padx=25, pady=(20, 5))

ttk.Label(
    form,
    text="Your personal finance journal ✨",
    style="Muted.TLabel"
).pack(anchor="w", padx=25, pady=(0, 20))

ttk.Label(form, text="Amount").pack(anchor="w", padx=25)
amount_entry = ttk.Entry(form)
amount_entry.pack(fill="x", padx=25, pady=5)

ttk.Label(form, text="Category").pack(anchor="w", padx=25)
category_entry = ttk.Entry(form)
category_entry.pack(fill="x", padx=25, pady=5)

category_dropdown = ttk.Combobox(form, state="readonly")
category_dropdown.pack(fill="x", padx=25, pady=5)
category_dropdown.bind(
    "<<ComboboxSelected>>",
    lambda e: category_entry.delete(0, tk.END) or category_entry.insert(0, category_dropdown.get())
)

ttk.Label(form, text="Note (optional)").pack(anchor="w", padx=25)
desc_entry = ttk.Entry(form)
desc_entry.pack(fill="x", padx=25, pady=(5, 15))

ttk.Button(
    form,
    text="Add to diary ✨",
    style="Primary.TButton",
    command=add_transaction
).pack(fill="x", padx=25, pady=(0, 25))


# ---- SUMMARY CARD ----
summary = tk.Frame(top, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
summary.pack(side="right", fill="y")

ttk.Label(summary, text="This month 🌸", font=("Segoe UI", 14, "bold"), background=CARD).pack(anchor="w", padx=20, pady=(20, 10))
total_label = ttk.Label(summary, text="₹0", font=("Segoe UI", 22, "bold"), background=CARD)
total_label.pack(anchor="w", padx=20)

ttk.Label(summary, text="Top category", style="Muted.TLabel", background=CARD).pack(anchor="w", padx=20, pady=(15, 0))
top_category_label = ttk.Label(summary, text="—", font=("Segoe UI", 12, "bold"), background=CARD)
top_category_label.pack(anchor="w", padx=20)

ttk.Button(summary, text="See spending story 📊", command=show_plot).pack(fill="x", padx=20, pady=20)


# -------- HISTORY --------
history = tk.Frame(root, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
history.pack(fill="both", expand=True, padx=30, pady=(0, 30))

view_bar = tk.Frame(history, bg=CARD)
view_bar.pack(fill="x", padx=20, pady=10)

ttk.Button(view_bar, text="All", command=lambda: set_view("ALL")).pack(side="left", padx=5)
ttk.Button(view_bar, text="This Week", command=lambda: set_view("WEEK")).pack(side="left", padx=5)
ttk.Button(view_bar, text="This Month", command=lambda: set_view("MONTH")).pack(side="left", padx=5)

columns = ("Date", "Category", "Amount", "Note")
tree = ttk.Treeview(history, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")
tree.column("Note", anchor="w", width=350)
tree.pack(fill="both", expand=True, padx=20, pady=10)

tree.bind("<<TreeviewSelect>>", on_row_select)

delete_btn = ttk.Button(
    history,
    text="Delete Entry",
    style="Danger.TButton",
    command=delete_transaction
)
delete_btn.pack(anchor="e", padx=20, pady=(0, 15))
delete_btn.state(["disabled"])


refresh_ui()
root.mainloop()
