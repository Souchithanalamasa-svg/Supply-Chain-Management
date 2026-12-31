# Supply Chain and Vendor Management System

# Lists to store vendor, product and order details

vendors = []
products = []
orders = []


# Function to add vendors
def add_vendor():

    number = int(input("How many vendors do you want to add? "))

    for i in range(number):

        print("\nEnter Vendor Details")

        vendor_id = input("Enter Vendor ID: ")
        vendor_name = input("Enter Vendor Name: ")
        location = input("Enter Location: ")
        contact = input("Enter Contact Number: ")
        rating = float(input("Enter Vendor Rating (1 to 5): "))

        vendor = {
            "ID": vendor_id,
            "Name": vendor_name,
            "Location": location,
            "Contact": contact,
            "Rating": rating
        }

        vendors.append(vendor)

        print("Vendor added successfully!")


# Function to display all vendors
def display_vendors():

    if len(vendors) == 0:
        print("No vendors available.")

    else:
        for vendor in vendors:

            print("\nVendor ID:", vendor["ID"])
            print("Vendor Name:", vendor["Name"])
            print("Location:", vendor["Location"])
            print("Contact:", vendor["Contact"])
            print("Rating:", vendor["Rating"])


# Function to search vendor using ID
def search_vendor():

    search_id = input("Enter Vendor ID to search: ")

    found = False

    for vendor in vendors:

        if vendor["ID"] == search_id:

            print("\nVendor Found!")
            print("Vendor Name:", vendor["Name"])
            print("Location:", vendor["Location"])
            print("Contact:", vendor["Contact"])
            print("Rating:", vendor["Rating"])

            found = True
            break

    if found == False:
        print("Vendor not found.")


# Function to display vendors with rating >= 4
def high_rating_vendors():

    found = False

    for vendor in vendors:

        if vendor["Rating"] >= 4:

            print("\nVendor ID:", vendor["ID"])
            print("Vendor Name:", vendor["Name"])
            print("Rating:", vendor["Rating"])

            found = True

    if found == False:
        print("No vendors with rating 4 or above.")


# Function to add products
def add_product():

    number = int(input("How many products do you want to add? "))

    for i in range(number):

        print("\nEnter Product Details")

        product_id = input("Enter Product ID: ")
        product_name = input("Enter Product Name: ")
        category = input("Enter Product Category: ")
        price = float(input("Enter Product Price: "))
        stock = int(input("Enter Available Stock: "))

        product = {
            "ID": product_id,
            "Name": product_name,
            "Category": category,
            "Price": price,
            "Stock": stock
        }
        products.append(product)

        print("Product added successfully!")


# Function to display all products
def display_products():

    if len(products) == 0:
        print("No products available.")

    else:
        for product in products:

            print("\nProduct ID:", product["ID"])
            print("Product Name:", product["Name"])
            print("Category:", product["Category"])
            print("Price:", product["Price"])
            print("Available Stock:", product["Stock"])


# Function to check low stock products
def low_stock_products():

    found = False

    for product in products:

        if product["Stock"] <= 5:

            print("\nProduct Name:", product["Name"])
            print("Product ID:", product["ID"])
            print("Available Stock:", product["Stock"])

            found = True

    if found == False:
        print("No low stock products available.")


# Function to display products by category
def search_product_category():

    search_category = input("Enter Product Category: ")

    found = False

    for product in products:

        if product["Category"].lower() == search_category.lower():

            print("\nProduct ID:", product["ID"])
            print("Product Name:", product["Name"])
            print("Price:", product["Price"])
            print("Stock:", product["Stock"])

            found = True

    if found == False:
        print("No products found in this category.")


# Function to create an order
def create_order():

    if len(products) == 0:
        print("Please add products first.")

    else:

        product_id = input("Enter Product ID: ")
        quantity = int(input("Enter Required Quantity: "))

        found = False

        for product in products:

            if product["ID"] == product_id:

                found = True

                if quantity <= 0:

                    print("Please enter a valid quantity.")

                elif product["Stock"] >= quantity:

                    total_amount = product["Price"] * quantity

                    product["Stock"] = product["Stock"] - quantity

                    order = {
                        "Product ID": product["ID"],
                        "Product Name": product["Name"],
                        "Quantity": quantity,
                        "Total Amount": total_amount
                    }

                    orders.append(order)

                    print("\nOrder Created Successfully!")
                    print("Product Name:", product["Name"])
                    print("Quantity:", quantity)
                    print("Total Amount:", total_amount)
                    print("Remaining Stock:", product["Stock"])

                else:

                    print("Insufficient Stock!")
                    print("Available Stock:", product["Stock"])

                break

        if found == False:
            print("Product ID not found.")


# Function to calculate vendor performance
def vendor_performance():

    if len(vendors) == 0:
        print("No vendors available.")

    else:

        vendor_id = input("Enter Vendor ID: ")

        found = False

        for vendor in vendors:

            if vendor["ID"] == vendor_id:

                rating = vendor["Rating"]

                print("\nVendor Name:", vendor["Name"])
                print("Vendor Rating:", rating)

                if rating >= 4.5:
                    print("Vendor Category: Excellent Vendor")

                elif rating >= 3.5:
                    print("Vendor Category: Good Vendor")

                elif rating >= 2.5:
                    print("Vendor Category: Average Vendor")

                else:
                    print("Vendor Category: Poor Vendor")

                found = True
                break

        if found == False:
            print("Vendor not found.")


# Main menu
while True:

    print("\n========== SUPPLY CHAIN MANAGEMENT ==========")
    print("1. Add Vendor")
    print("2. Display All Vendors")
    print("3. Search Vendor")
    print("4. Add Product")
    print("5. Display All Products")
    print("6. Check Low Stock Products")
    print("7. Create Order")
    print("8. Calculate Vendor Performance")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_vendor()

    elif choice == "2":
        display_vendors()

    elif choice == "3":
        search_vendor()

    elif choice == "4":
        add_product()

    elif choice == "5":
        display_products()

    elif choice == "6":
        low_stock_products()

    elif choice == "7":
        create_order()

    elif choice == "8":
        vendor_performance()

    elif choice == "9":
        print("Thank you for using Supply Chain Management System!")
        break

    else:
        print("Invalid choice. Please try again.")

