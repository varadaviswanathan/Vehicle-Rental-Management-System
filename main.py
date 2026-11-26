from vehicle import *
from customer import *
from rental import *

while True:

    print("\n==============================")
    print(" VEHICLE RENTAL SYSTEM")
    print("==============================")

    print("1. Add Vehicle")
    print("2. View Vehicles")
    print("3. Add Customer")
    print("4. Rent Vehicle")
    print("5. Return Vehicle")
    print("6. Rental History")
    print("7. Exit")

    choice = int(input("Enter Choice : "))

    if choice == 1:
        add_vehicle()

    elif choice == 2:
        view_vehicle()

    elif choice == 3:
        add_customer()

    elif choice == 4:
        rent_vehicle()

    elif choice == 5:
        return_vehicle()

    elif choice == 6:
        rental_history()

    elif choice == 7:
        print("Thank You")
        break

    else:
        print("Invalid Choice")