from database import cursor, db

def add_vehicle():
    print("\n----- Add Vehicle -----")

    vehicle_name = input("Enter Vehicle Name: ")
    vehicle_type = input("Enter Vehicle Type (Car/Bike): ")
    brand = input("Enter Brand: ")
    rent_per_day = float(input("Enter Rent Per Day: "))

    status = "Available"

    sql = """
    INSERT INTO vehicles(vehicle_name, vehicle_type, brand, rent_per_day, status)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        vehicle_name,
        vehicle_type,
        brand,
        rent_per_day,
        status
    )

    cursor.execute(sql, values)
    db.commit()

    print("Vehicle Added Successfully!")

def view_vehicle():

    cursor.execute("SELECT * FROM vehicles")
    data = cursor.fetchall()

    print("\n" + "="*95)
    print(" " * 35 + "VEHICLE LIST")
    print("="*95)

    print(f"{'ID':<5}{'Vehicle':<20}{'Type':<12}{'Brand':<20}{'Rent/Day':<15}{'Status'}")
    print("-"*95)

    for row in data:
        print(f"{row[0]:<5}{row[1]:<20}{row[2]:<12}{row[3]:<20}₹{float(row[4]):<14.2f}{row[5]}")

    print("="*95)