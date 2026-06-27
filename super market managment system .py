from datetime import datetime

print("===========================================")
print("      SUPERMARKET MANAGEMENT SYSTEM")
print("===========================================")

# ==========================
# Customer Details
# ==========================
customer_name = input("Enter Customer Name: ")
contact_number = int(input("Enter Mobile Number: "))

# ==========================
# Shopping Cart
# ==========================
cart = []

while True:

    print("\n========== AVAILABLE ITEMS ==========")
    print("1. Rice = ₹60/kg")
    print("2. Wheat = ₹50/kg")
    print("3. Milk = ₹30")
    print("4. Bread = ₹40")
    print("5. Eggs = ₹8 each")
    print("6. Apple = ₹120/kg")
    print("7. Banana = ₹60/dozen")
    print("8. Cool Drink = ₹50")
    print("9. Biscuits = ₹20")
    print("10. Chocolate = ₹100")

    choice = input("\n👉 Choose Item (1-10): ")
    quantity = int(input("Enter Quantity: "))

    if choice == "1":
        product = "Rice"
        price = 60
        Stock = 100

    elif choice == "2":
        product = "Wheat"
        price = 50
        Stock = 60

    elif choice == "3":
        product = "Milk"
        price = 30
        Stock = 50

    elif choice == "4":
        product = "Bread"
        price = 40
        Stock = 80

    elif choice == "5":
        product = "Eggs"
        price = 8
        Stock = 45

    elif choice == "6":
        product = "Apple"
        price = 120
        Stock = 62

    elif choice == "7":
        product = "Banana"
        price = 60
        Stock = 78

    elif choice == "8":
        product = "Cool Drink"
        price = 50
        Stock = 78

    elif choice == "9":
        product = "Biscuits"
        price = 20
        Stock = 100

    elif choice == "10":
        product = "Chocolate"
        price = 100
        Stock = 120

    else:
        print("❌ Invalid Choice!")
        continue

    total_price = price * quantity
    Stock= Stock - quantity

    item = {
        "product": product,
        "price": price,
        "quantity": quantity,
        "total": total_price,
        "Stock": Stock
    }

    cart.append(item)

    print("✅ Product Added Successfully!")

    again = input("\n🛒 Add Another Product? (yes/no): ")

    if again.lower() == "no":
        break

# ==========================
# Payment Method
# ==========================
print("\n💳 Payment Method")
print("1. Cash 💵")
print("2. UPI 📱")
print("3. Card 💳")

payment = input("Choose Payment Method (1/2/3): ")

if payment == "1":
    payment_method = "Cash 💵"

elif payment == "2":
    payment_method = "UPI 📱"

elif payment == "3":
    payment_method = "Card 💳"

else:
    payment_method = "Unknown"

# ==========================
# Bill Calculations
# ==========================
grand_total = 0

for item in cart:
    grand_total += item["total"]

gst = grand_total * 5 / 100

if grand_total >= 1000:
    discount = grand_total * 10 / 100
else:
    discount = 0

final_amount = grand_total + gst - discount

# ==========================
# Print Bill
# ==========================
print("\n======================================")
print("🛒      SUPERMARKET BILL")
print("======================================")

print("📅 Date & Time :", datetime.now().strftime("%d-%m-%Y %I:%M %p"))
print("👤 Customer Name :", customer_name)
print("📱 Mobile Number :", contact_number)
print("💳 Payment Method :", payment_method)

print("\n--------------------------------------")

for item in cart:
    print("🛍️ Product :", item["product"])
    print("💵 Price :", item["price"])
    print("🔢 Quantity :", item["quantity"])
    print("Stock :", item ["Stock"])
    print("💰 Total :", item["total"])
    print("--------------------------------------")

print("💰 Grand Total : ₹", grand_total)
print("🧾 GST (5%) : ₹", gst)
print("🎁 Discount : ₹", discount)
print("💳 Final Amount : ₹", final_amount)

if final_amount >= 2000:
    print("🎉 Congratulations! You Won a Free Shopping Bag 🛍️")

# ==========================
# Save Bill to File
# ==========================
file = open("bill.txt", "a", encoding="utf-8", errors="ignore")

file.write("\n=====================================\n")
file.write("SUPERMARKET BILL\n")
file.write("=====================================\n")
file.write(f"Date & Time : {datetime.now().strftime('%d-%m-%Y %I:%M %p')}\n")
file.write(f"Customer Name : {customer_name}\n")
file.write(f"Mobile Number : {contact_number}\n")
file.write(f"Payment Method : {payment_method}\n\n")

for item in cart:
    file.write(
        f"{item['product']} | Qty: {item['quantity']} | "
        f"Price: ₹{item['price']} | Total: ₹{item['total']}\n"
    )

file.write(f"\nGrand Total : ₹{grand_total}\n")
file.write(f"GST (5%) : ₹{gst}\n")
file.write(f"Discount : ₹{discount}\n")
file.write(f"Final Amount : ₹{final_amount}\n")
file.write("=====================================\n")

print("======================================")
print("🙏 Thank You! Visit Again 😊")
print("📄 Bill Saved Successfully (bill.txt)")

file.close()