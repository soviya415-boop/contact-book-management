# Contact Book Management System

contacts = {}

def add_contact():
    print("\n--- Add Contact ---")
    name = input("Enter Name: ")
    
    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ")
    email = input("Enter Email Address: ")
    address = input("Enter Address: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email,
        "Address": address
    }

    print("Contact Added Successfully!")

def view_contacts():
    print("\n--- Contact List ---")

    if len(contacts) == 0:
        print("No contacts available.")
        return

    count = 1
    for name, details in contacts.items():
        print("\nContact", count)
        print("Name    :", name)
        print("Phone   :", details["Phone"])
        print("Email   :", details["Email"])
        print("Address :", details["Address"])
        count += 1

def search_contact():
    print("\n--- Search Contact ---")
    
    choice = input("Search by (1-Name / 2-Phone): ")

    found = False

    if choice == "1":
        search_name = input("Enter Name: ")

        for name, details in contacts.items():
            if name.lower() == search_name.lower():
                print("\nContact Found")
                print("Name    :", name)
                print("Phone   :", details["Phone"])
                print("Email   :", details["Email"])
                print("Address :", details["Address"])
                found = True
                break

    elif choice == "2":
        search_phone = input("Enter Phone Number: ")

        for name, details in contacts.items():
            if details["Phone"] == search_phone:
                print("\nContact Found")
                print("Name    :", name)
                print("Phone   :", details["Phone"])
                print("Email   :", details["Email"])
                print("Address :", details["Address"])
                found = True
                break

    if not found:
        print("Contact Not Found!")

def update_contact():
    print("\n--- Update Contact ---")

    name = input("Enter Contact Name to Update: ")

    if name in contacts:

        print("\nExisting Details")
        print("Phone   :", contacts[name]["Phone"])
        print("Email   :", contacts[name]["Email"])
        print("Address :", contacts[name]["Address"])

        new_phone = input("Enter New Phone Number: ")
        new_email = input("Enter New Email Address: ")
        new_address = input("Enter New Address: ")

        contacts[name]["Phone"] = new_phone
        contacts[name]["Email"] = new_email
        contacts[name]["Address"] = new_address

        print("Contact Updated Successfully!")

    else:
        print("Contact Not Found!")

def delete_contact():
    print("\n--- Delete Contact ---")

    name = input("Enter Contact Name to Delete: ")

    if name in contacts:
        confirm = input("Are you sure? (yes/no): ")

        if confirm.lower() == "yes":
            del contacts[name]
            print("Contact Deleted Successfully!")
        else:
            print("Deletion Cancelled.")
    else:
        print("Contact Not Found!")

def total_contacts():
    print("\n--- Total Contacts ---")
    print("Total Contacts Stored :", len(contacts))

def menu():
    while True:
        print("\n")
        print("=" * 45)
        print("      CONTACT BOOK MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Count Contacts")
        print("7. Exit")
        print("=" * 45)

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            update_contact()

        elif choice == "5":
            delete_contact()

        elif choice == "6":
            total_contacts()

        elif choice == "7":
            print("\nThank You for Using Contact Book!")
            break

        else:
            print("Invalid Choice! Please Try Again.")

# Main Program
menu()
