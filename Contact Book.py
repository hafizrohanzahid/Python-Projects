"""Contact Book"""
print(__doc__)
contact_book={
    "Ali":"555-978389",
    "Sara":"555-098787",
    "Ahmed":"555-127397",
    "Babar":"555-897766",
    "Aliza":"555-908878"
}
while True:
    Choices=["Add","Update","Delete","View","Exit"]
    for i,j in enumerate(Choices, start=1):
        print(f"{i}.{j}")
    choice=int(input("Enter Your Choice (1-5):"))
    if choice==1:
        name=input("Enter a name:")
        phone=input("Enter a phone number:")
        if name in contact_book:
            print("Contact already existing")
        else:
            contact_book[name]=phone
            print("Contact Added")
    elif choice==2:
        key=input("Enter the key you want to update:")
        phone2=input("Enter a updated number:")
        if key in contact_book:
            contact_book[key]=phone2
            print(f"{key} key updated successfully")
        else:
            print(f"{key} key does not exist in list")
    elif choice==3:
        key2=input("Enter the key you want to delete:")
        if key2 in contact_book:
            del contact_book[key2]
            print(f"{key2} key deleted successfuly")
        else:
            print(f"{key2} key not exist")
    elif choice==4:
        for a,b in contact_book.items():
            print(f"Contact: {a} | Phone: {b}")
    elif choice==5:
        print("Exiting Contact Book, Good Bye!")
        break
    else:
        print("incorrect entry, Select number (1-3):")


