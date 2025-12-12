e = []
while True:
    print("\nEvent Registration Menu:")
    print("1. Register Attendee")
    print("2. Check-in Attendee")
    print("3. Generate Attendee List")
    print("4. Exit")
    c = int(input("Enter your choice: "))
    match c:
        case 1:
            n = input("Enter the attendee's name: ")
            if n not in e:
                e.append(n)
                print(f"{n} has been registered for the event.")
            else:
                print(f"{n} is already registered for the event.")
        
        case 2:
            n = input("Enter the attendee's name to check in: ")
            if n in e:
                print(f"{n} has been checked in.")
            else:
                print(f"{n} is not registered for the event.")
        
        case 3:
            if not e:
                print("No attendees are registered for the event yet.")
            else:
                print("Registered Attendee List:")
                for i, n in enumerate(e):
                    print(f"{i+1}. {n}")
        
        case 4:
            print("Exit")
            break
        
        case _:
            print("NOT FOUND.")
