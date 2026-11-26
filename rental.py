from database import cursor, db
from datetime import date

def rent_vehicle():

    print("\n----- Rent Vehicle -----")

    customer_id = int(input("Enter Customer ID: "))
    vehicle_id = int(input("Enter Vehicle ID: "))

    # Check vehicle status
    cursor.execute(
        "SELECT status FROM vehicles WHERE vehicle_id=%s",
        (vehicle_id,)
    )

    result = cursor.fetchone()

    if result is None:
        print("Vehicle not found.")
        return

    if result[0] != "Available":
        print("Vehicle is already rented.")
        return

    sql = """
    INSERT INTO rentals(customer_id, vehicle_id, rent_date)
    VALUES(%s,%s,%s)
    """

    values = (customer_id, vehicle_id, date.today())

    cursor.execute(sql, values)

    cursor.execute(
        "UPDATE vehicles SET status='Rented' WHERE vehicle_id=%s",
        (vehicle_id,)
    )

    db.commit()

    print("Vehicle Rented Successfully!")

from datetime import date

def return_vehicle():

    print("\n----- Return Vehicle -----")

    rental_id = int(input("Enter Rental ID: "))
    days = int(input("Enter Number of Rental Days: "))

    cursor.execute("""
    SELECT vehicle_id
    FROM rentals
    WHERE rental_id=%s
    """,(rental_id,))

    vehicle = cursor.fetchone()

    if vehicle is None:
        print("Rental Not Found")
        return

    vehicle_id = vehicle[0]

    cursor.execute("""
    SELECT rent_per_day
    FROM vehicles
    WHERE vehicle_id=%s
    """,(vehicle_id,))

    rent = cursor.fetchone()[0]

    total = rent * days

    cursor.execute("""
    UPDATE rentals
    SET
    return_date=%s,
    total_amount=%s
    WHERE rental_id=%s
    """,(date.today(),total,rental_id))

    cursor.execute("""
    UPDATE vehicles
    SET status='Available'
    WHERE vehicle_id=%s
    """,(vehicle_id,))

    db.commit()

    print("Vehicle Returned Successfully")
    print("Total Bill =",total)


def rental_history():
    
    print("\n========== RENTAL HISTORY ==========\n")

    sql = """
    SELECT
        rentals.rental_id,
        customers.customer_name,
        vehicles.vehicle_name,
        rentals.rent_date,
        rentals.return_date,
        rentals.total_amount

    FROM rentals

    JOIN customers
    ON rentals.customer_id = customers.customer_id

    JOIN vehicles
    ON rentals.vehicle_id = vehicles.vehicle_id
    """

    cursor.execute(sql)

    data = cursor.fetchall()

    if len(data) == 0:
        print("No Rental History Found")
        return

    for row in data:

        print("------------------------------")
        print("Rental ID    :", row[0])
        print("Customer     :", row[1])
        print("Vehicle      :", row[2])
        print("Rent Date    :", row[3])
        print("Return Date  :", row[4])
        print("Total Amount :", row[5])