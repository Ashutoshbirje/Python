gb = []
while True:
    print("\nGRADECARD Menu:")
    print("1. Add student")
    print("2. Calculate average score")
    print("3. Display gradebook")
    print("4. Display student details by name")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            name = input("Enter the student's name: ")
            score = float(input("Enter the test score: "))
            student = [name, score]
            gb.append(student)
            print(f"{name} added to the gradebook with a score of {score:.2f}")
        
        case 2:
            if not gb:
                print("Gradebook is empty.")
            else:
                total = sum(score for _, score in gb)
                avg = total / len(gb)
                print(f"Average test score: {avg:.2f}")
        
        case 3:
            if not gb:
                print("Gradebook is empty.")
            else:
                print("Student Gradebook:")
                for name, score in gb:
                    print(f"Name: {name}, Score: {score:.2f}")
        
        case 4:
            if not gb:
                print("Gradebook is empty.")
            else:
                search_name = input("Enter the student's name: ")
                found = False
                for name, score in gb:
                    if name == search_name:
                        print(f"Name: {name}, Score: {score:.2f}")
                        found = True
                        break
                if not found:
                    print(f"{search_name} not found in the gradebook.")
        
        case 5:
            print("Exit")
            break
        
        case _:
            print("NOT FOUND")
