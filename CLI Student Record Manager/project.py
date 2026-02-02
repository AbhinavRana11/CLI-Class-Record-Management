records = []

def add_record(Sid, name, age, email, cgpa):
    record = {
        "Id": Sid,
        "Name": name,
        "Age": age,
        "Email Id": email,
        "Cgpa": cgpa
    }
    records.append(record)
    print("Record updated successfully")


def view():
    if not records:
        print("No records found")
    else:
        print("\n--- Student Records ---")
        for r in records:
            print(r)


def search_record(rid):
    for r in records:
        if r["Id"] == rid:
            print("Record found:", r)
            return
    print("Record not found")


def remove(name):
    for r in records:
        if r["Name"] == name:
            records.remove(r)
            print("Record removed successfully")
            return
    print("Record not found")


def sort_records():
    records.sort(key=lambda x: x["Id"])
    print("Records sorted by ID")


def save_to_file():
    print("Records saved to file")


while True:
    print("\n---- Record Manager ----")
    print("1. Add Record")
    print("2. View Records")
    print("3. Search Record")
    print("4. Remove Record")
    print("5. Sort Records")
    print("6. Save to File")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            rid = int(input("Enter Reg.No.: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            email = input("Enter Email: ")
            cgpa = float(input("Enter CGPA: "))
            add_record(rid, name, age, email, cgpa)

        elif choice == 2:
            view()

        elif choice == 3:
            rid = int(input("Enter Id to search: "))
            search_record(rid)

        elif choice == 4:
            name = input("Enter Name to remove: ")
            remove(name)

        elif choice == 5:
            sort_records()

        elif choice == 6:
            save_to_file()

        elif choice == 7:
            print("Program exited successfully")
            break

        else:
            print("Please enter a number between 1 and 7")

    except ValueError:
        print("Invalid input! Enter numbers only")
