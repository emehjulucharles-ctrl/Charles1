# equipment_booking_system.py

import sqlite3

# -----------------------------
# Database Setup
# -----------------------------
conn = sqlite3.connect("equipment.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student TEXT NOT NULL,
    equipment TEXT NOT NULL,
    date TEXT NOT NULL
)
""")

conn.commit()

# -----------------------------
# Functions
# -----------------------------
def menu():
    print("\n===== Equipment Booking System =====")
    print("1. Add Equipment")
    print("2. Record Booking")
    print("3. View Bookings")
    print("4. Search Bookings")
    print("5. Exit")

def add_equipment():
    name = input("Enter equipment name: ").strip()

    if not name:
        print("❌ Error: Name cannot be empty")
        return

    try:
        cursor.execute("INSERT INTO equipment (name) VALUES (?)", (name,))
        conn.commit()
        print("✅ Equipment added successfully")
    except sqlite3.IntegrityError:
        print("❌ Error: Equipment already exists")

def record_booking():
    student = input("Enter student name: ").strip()
    item = input("Enter equipment name: ").strip()
    date = input("Enter date (YYYY-MM-DD): ").strip()

    if not student or not item or not date:
        print("❌ Error: All fields are required")
        return

    # Check equipment exists
    cursor.execute("SELECT * FROM equipment WHERE name = ?", (item,))
    if not cursor.fetchone():
        print("❌ Error: Equipment does not exist")
        return

    # Prevent duplicate booking
    cursor.execute(
        "SELECT * FROM bookings WHERE equipment = ? AND date = ?",
        (item, date)
    )
    if cursor.fetchone():
        print("❌ Error: Equipment already booked on this date")
        return

    # Simple date validation
    if len(date) != 10 or date[4] != "-" or date[7] != "-":
        print("❌ Error: Invalid date format (YYYY-MM-DD)")
        return

    cursor.execute(
        "INSERT INTO bookings (student, equipment, date) VALUES (?, ?, ?)",
        (student, item, date)
    )
    conn.commit()

    print("✅ Booking recorded successfully")

def view_bookings():
    cursor.execute("SELECT student, equipment, date FROM bookings")
    rows = cursor.fetchall()

    if not rows:
        print("No bookings found")
        return

    print("\n--- Booking Records ---")
    for student, equipment, date in rows:
        print(f"{student} booked {equipment} on {date}")

def search_bookings():
    keyword = input("Enter student or equipment name: ").strip()

    if not keyword:
        print("❌ Error: Search cannot be empty")
        return

    cursor.execute("""
        SELECT student, equipment, date 
        FROM bookings 
        WHERE student LIKE ? OR equipment LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    results = cursor.fetchall()

    if not results:
        print("No matching records found")
        return

    print("\n--- Search Results ---")
    for student, equipment, date in results:
        print(f"{student} booked {equipment} on {date}")

# -----------------------------
# Main Program
# -----------------------------
while True:
    menu()
    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_equipment()
    elif choice == "2":
        record_booking()
    elif choice == "3":
        view_bookings()
    elif choice == "4":
        search_bookings()
    elif choice == "5":
        print("Exiting system...")
        break
    else:
        print("❌ Invalid choice. Try again.")

# Close database connection
conn.close()