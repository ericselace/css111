import csv 
from datetime import datetime 
import math 
import os
ADMIN_PASSWORD= "selace1999"
SALES_FILE = "sales.csv"
INVENTORY_FILE = "inventory.csv"
def main():

    

    inventory = load_inventory()
    while True:
        print("\n=== SMART-STOCK SELACE ===")
        print("1. Gérant Mode (Cashier)")
        print("2. Administrateur Mode")
        print("3. Quit")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            cashier_mode(inventory)
        elif choice == '2':
            admin_mode()
        elif choice == '3':
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
def admin_mode():
    print("welcome on the SMART STOCK SELACE in mode admin")
    password = input("Please enter admin password: ").strip()
    if password != ADMIN_PASSWORD:
        print("Access denied.")
        return
    try:
        with open(SALES_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            print("\n=== SALES REPORT ===")
            for row in reader:
                print(', '.join(row))
    except FileNotFoundError:
        print("No sales recorded yet.")
def record_sale(cart):
    file_exists = os.path.isfile(SALES_FILE)
    with open(SALES_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['date', 'id', 'name', 'quantity', 'unit_price', 'total'])
        for item in cart:
            writer.writerow([
                datetime.now().isoformat(),
                item['id'],
                item['name'],
                item['quantity'],
                item['price'],
                item['total']
            ])
def print_receipt(cart):
    total = sum(item['total'] for item in cart)
    print("\n========= RECEIPT =========")
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("SELACE STORE thanks you for your visit. Together with you, we make the best team. Your satisfaction is our mission.")
    if not cart:
        print("No items purchased.")
    else:
        for item in cart:
            print(f"{item['id']} - {item['name']} x{item['quantity']} @ {item['price']:.2f} = {item['total']:.2f}")
    print("---------------------------")
    print(f"TOTAL = ${total:.2f}")
    print("===========================\n")
    def save_inventory(inventory):
        with open(INVENTORY_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['id', 'name', 'price', 'stock'])
            writer.writeheader()
            for pid, data in inventory.items():
                writer.writerow({
                    'id': pid,
                    'name': data['name'],
                    'price': data['price'],
                    'stock': data['stock']
                })
def cashier_mode(inventory):
    cart = []
    while True:
        pid = input("Enter Product ID (or 'done' to finish): ").strip()
        if pid.lower() == 'done':
            break
        if pid not in inventory:
            print("Product not found.")
            continue
        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Invalid quantity.")
            continue
        product = inventory[pid]
        if quantity > product['stock']:
            print(f"Not enough stock. Available: {product['stock']}")
            continue
        total_price = quantity * product['price']
        cart.append({
            'id': pid,
            'name': product['name'],
            'price': product['price'],
            'quantity': quantity,
            'total': total_price
        })
        inventory[pid]['stock'] -= quantity
        print(f"Added {quantity} x {product['name']} to cart.")
    if cart:
        print_receipt(cart)
        record_sale(cart)
        save_inventory(inventory)
    else:
        print(f"ERROR: {INVENTORY_FILE} not found.")
    return inventory
def load_inventory():
    inventory = {}
    try:
        with open(INVENTORY_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                inventory[row['id']] = {
                    'name': row['name'],
                    'price': float(row['price']),
                    'stock': int(row['stock'])
                }
    except FileNotFoundError:
        print(f"ERROR: {INVENTORY_FILE} not found.")
    return inventory

if __name__ == "__main__":
    main()