# Hostel Room Allocation System

rooms = [101, 102, 103, 104, 105]
students = {}

while True:
    print("\n===== HOSTEL ROOM ALLOCATION =====")
    print("1. Allocate Room")
    print("2. View Allocated Rooms")
    print("3. View Available Rooms")
    print("4. Remove Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        if name in students:
            print("This student already has a room.")

        elif len(rooms) == 0:
            print("No rooms are available.")

        else:
            room = rooms[0]
            students[name] = room
            rooms.remove(room)
            print("Room", room, "has been allocated to", name)

    elif choice == "2":
        if len(students) == 0:
            print("No rooms have been allocated.")

        else:
            print("\nAllocated Rooms")
            for name in students:
                print("Student Name:", name)
                print("Room Number :", students[name])
                print()

    elif choice == "3":
        if len(rooms) == 0:
            print("No rooms available.")
        else:
            print("Available Rooms:")
            for room in rooms:
                print(room)

    elif choice == "4":
        name = input("Enter student name to remove: ")

        if name in students:
            room = students[name]
            rooms.append(room)
            rooms.sort()
            del students[name]
            print("Room", room, "is now available.")
        else:
            print("Student not found.")

    elif choice == "5":
        print("Thank you for using Hostel Room Allocation System.")
        break

    else:
        print("Invalid choice. Please try again.")