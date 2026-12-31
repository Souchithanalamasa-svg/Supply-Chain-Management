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
