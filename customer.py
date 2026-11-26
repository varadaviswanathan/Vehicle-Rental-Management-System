from database import cursor, db

def add_customer():

    print("\n----- Add Customer -----")

    customer_name = input("Enter Customer Name: ")
    phone = input("Enter Phone Number: ")
    license_number = input("Enter License Number: ")

    sql = """
    INSERT INTO customers(customer_name, phone, license_number)
    VALUES(%s,%s,%s)
    """

    values = (customer_name, phone, license_number)

    cursor.execute(sql, values)
    db.commit()

    print("Customer Added Successfully!")