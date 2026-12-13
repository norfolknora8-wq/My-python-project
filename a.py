
records = {}

while True:
    print("A, Add student record")
    print("V, View all records")
    print("S, Search student records")
    print("Q, Quit")

    choice = input("Enter your choice: A/V/S/Q: ")

    if choice == "a":
        name = input("enter your name: ")
        roll_no = input("enter your roll_no: ")
        marks = input("enter your marks: ")

        records[roll_no] = {"Name": name, "Marks": marks}
        print("student record added successfully")

    elif choice == "v":
        if not records:
            print("no students record found.")

        else:
            for roll_no, details in records.items():
                print(f"Roll No: {roll_no} | Name: {details['Name']} | Marks: {details['Marks']}")

    elif choice == "s":
        search_roll = input("Enter roll number to search: ")
        student = records.get(search_roll)

        if student:
            print(f"record found -> roll no: {search_roll} | name: {student['Name']} | Marks: {student['Marks']}")

        else:
            print("not found -_-")

    elif choice == "q":
        print("exiting program -_-")
        break

    else:
        print("invalid choice. select A,V,S,Q.")
