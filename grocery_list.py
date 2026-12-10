grocery_list=[]
choice=""

while choice !="4":
    print("1. Add Item")
    print("2. View Your list")
    print("3. Remove An Item")
    print("4. Exit")
    choice=input("Pick from 1-4:")

    if choice=="1":
        grocery_list.append(input("Add an Item"))
    elif choice=="2":
        print(grocery_list)
    elif choice=="3":
        grocery_list.remove(input("Remove an Item"))
    elif choice=="4":
        print("Have a Good Day!")
    else:
        print("Invalid Choice Need to be 1 through 4,Try Again.")
