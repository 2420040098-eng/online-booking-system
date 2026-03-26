# Simple Ticket Booking System

seats = [0] * 10   # 10 seats (0 = available, 1 = booked)

def show_seats():
    print("\nSeat Status:")
    for i in range(len(seats)):
        status = "Available" if seats[i] == 0 else "Booked"
        print(f"Seat {i+1}: {status}")

while True:
    print("\n----- Ticket Booking System -----")
    print("1. Show Seats")
    print("2. Book Seat")
    print("3. Cancel Seat")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_seats()

    elif choice == "2":
        seat_no = int(input("Enter seat number to book (1-10): "))
        if 1 <= seat_no <= 10:
            if seats[seat_no - 1] == 0:
                seats[seat_no - 1] = 1
                print("Seat booked successfully!")
            else:
                print("Seat already booked!")
        else:
            print("Invalid seat number!")

    elif choice == "3":
        seat_no = int(input("Enter seat number to cancel (1-10): "))
        if 1 <= seat_no <= 10:
            if seats[seat_no - 1] == 1:
                seats[seat_no - 1] = 0
                print("Booking cancelled!")
            else:
                print("Seat is not booked!")
        else:
            print("Invalid seat number!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")