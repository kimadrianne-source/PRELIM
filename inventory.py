def get_price_category(price):
    if price < 50:
        return "Budget"
    elif price < 199:
        return "Mid-Range"
    else:
        return "Premium"

def check_stock_level(stock):
    if stock >= 10:
        return "OK"
    else:
        return "LOW STOCK - Recorder needed"

def save_product(name, price, category, stock, stock_status):
    with open('Inventory.txt', 'a', encoding='utf-8') as file:
        file.write(f"Product: {name} | Price: ₱{price:.2f} | Category: {category} | Stock: {stock} | Status: {stock_status}\n")

while True:
    #INPUT
    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock: "))

    #PROCESS
    category = get_price_category(price)
    stock_status = check_stock_level(stock)

    #OUTPUT
    print("\n--- PRODUCT INFO ---")
    print(f"Name: {name}")
    print(f"Price: ₱{price:.2f}")
    print(f"Category: {category}")
    print(f"Stock: {stock}")
    print(f"Status: {stock_status}")

    #SAVE
    save_product(name, price, category, stock, stock_status)

    #LOOP
    choice = input("\nAdd another product? (yes/no): ").lower()
    if choice != "yes":
        print("Exxiting....")
        break
