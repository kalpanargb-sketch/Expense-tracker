import sqlite3
from datetime import datetime

# -------------------- DATABASE SETUP --------------------
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    description TEXT,
    amount REAL
)
""")
conn.commit()

# -------------------- FUNCTIONS --------------------
def add_expense():
    category = input("Enter category (Food/Transport/Shopping/etc.): ")
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))
    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
                   (date, category, description, amount))
    conn.commit()
    print("✅ Expense added successfully!\n")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    print("\n------ All Expenses ------")
    for row in rows:
        print(f"ID:{row[0]} | Date:{row[1]} | Category:{row[2]} | Desc:{row[3]} | Amount:{row[4]}")
    print("--------------------------\n")


def update_expense():
    exp_id = int(input("Enter Expense ID to update: "))
    new_amount = float(input("Enter new amount: "))
    cursor.execute("UPDATE expenses SET amount=? WHERE id=?", (new_amount, exp_id))
    conn.commit()
    print("✅ Expense updated successfully!\n")


def delete_expense():
    exp_id = int(input("Enter Expense ID to delete: "))
    cursor.execute("DELETE FROM expenses WHERE id=?", (exp_id,))
    conn.commit()
    print("🗑️ Expense deleted successfully!\n")


def summary_report():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()
    print("\n------ Expense Summary by Category ------")
    for row in rows:
        print(f"Category: {row[0]} | Total Spent: {row[1]}")
    print("-----------------------------------------\n")


# -------------------- MAIN MENU --------------------
def menu():
    while True:
        print("\n===== Expense Tracker Menu =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Summary Report")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            summary_report()
        elif choice == "6":
            print("👋 Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.")


if __name__ == "__main__":
    menu()
    conn.close()
