print("Welcome to Mama Mboga Shop")

shop_items = {
    "Tomatoes" : "KES 20",
    "Sukuma" : "KES 20",
    "Onions" : "KES 10",
    "Spinach" : "KES 15",
    "Garlic" : "KES 25",
}

customer_name = input("Please enter your name: ")
print(f"Karibu, {customer_name}")

customer_order = input("Please enter your order:")

total_cost = int(shop_items[customer_order].strip().replace("KES ", ""))

print(f"Your total cost is KES {total_cost}")


