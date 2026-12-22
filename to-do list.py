"""to-do list"""
print(__doc__)
Contacts=["Ali","Sara","Rohaan","Bilal"]
while True:
    print("\n--- Contact Manager ---")
    list=["Add Contact","Search Contact","Remove Contact","View Contact","Exit"]
    for i,j in enumerate(list, start=1):
        print(f"{i}.{j}")

    Choice=int(input("Enter your choice (1-5):"))
    if Choice==1:
        name=input("Enter the contact you want to add:")
        if name in Contacts:
            print(f"{name} already exist in contacts")
        else:
            Contacts.append(name)
            print("Contact Added Successfully")

    elif Choice==2:
        name=input("Enter the contact you want to search:")
        if name in Contacts:
            print("Contact Found")
        else:
            print("Contact not found")

    elif Choice==3:
        name=input("Enter the contact you want to remove:")
        if name in Contacts:
            Contacts.remove(name)
            print("Contact removed")
        else:
            print("Contact does not exist")

    elif Choice==4:
        if len(Contacts)==0:
            print("No contacts available")
        else:
            print("Contact List")
            for c in Contacts:
                print("-",c)

    elif Choice==5:
        print("Exiting contact manager, Good bye!")
        break 

    else:
        print("Invalid choice enter number (1-5)")

