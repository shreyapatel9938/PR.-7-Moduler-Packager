from toolkit import datetime_modul as dt

from toolkit import math_modul as mm

from toolkit import random_modul as rm

import uuid

from toolkit import fileops_modul as fo

from toolkit import explorer_modul as em




def main():
    print("=" * 25)
    print("Welcome to Multi-Utility Toolkit")
    print("=" * 25)

    while True:
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("=" * 25)


        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number!")
            continue

        match choice:
            case 1:
                while True:
                    print("\nDatetime and Time Operations:")
                    print("1. Display current date and time")
                    print("2. Calculate difference between two dates/times")
                    print("3. Format date into custom format")
                    print("4. stopwatch")
                    print("5. Countdown Timer")
                    print("6. Back to Main Menu")

                    try:
                        sub_choice = int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input. Please enter a number!")
                        continue
                    
                    if sub_choice == 1:
                        print(f"\nCurrent Date and Time: {dt.current_datetime()}")
                        print("=" * 25)
                        print()

                    elif sub_choice == 2:
                        date1 = input("Enter the first date: (YYYY-MM-DD): ")
                        date2 = input("Enter the second date: (YYYY-MM-DD): ")

                        result = dt.date_difference(date1,date2)
                        print(f"Difference: {result}")
                        print("=" * 25)
                        print()

                    elif sub_choice == 3:
                        date = input("Enter date (YYYY-MM-DD): ")
                        result = dt.format_date(date)
                        print("Formatted Date:",result)
                        print("=" * 25)
                        print()

                    elif sub_choice == 4:
                        dt.stopwatch()
                        print("=" * 25)
                        print()

                    elif sub_choice == 5:
                        seconds = int(input("Enter countdown time in seconds: "))
                        dt.countdown(seconds)
                        print("=" * 25)
                        print()

                    elif sub_choice == 6:
                        print()
                        break

                    else:
                        print("Invalid choice. Please enter valid choice!")
                        print()


            case 2:
                while True:
                    print("\nMathematical Operations:")
                    print("1. Calculate Factorial")
                    print("2. Solve Compound Interest")
                    print("3. Trigonometric Calculation")
                    print("4. Area of Geometric shapes")
                    print("5. Logarithm")
                    print("6. Back to Main Menu")

                    try:
                        sub_choice = int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input. Please enter a number!")
                        continue

                    if sub_choice == 1:
                        try:
                            num = int(input("\nEnter a number: "))
                            result = mm.factorial(num)

                            if result is None:
                                print("Factorial is not possible for negative numbers!")
                            else:
                                print("Factorial:", result) 

                            print("=" * 25)
                            print()  

                        except ValueError:
                            print("Please enter a valid integer!")


                    elif sub_choice == 2:
                        principal = float(input("\nEnter principal amount: "))
                        rate = float(input("Enter rate of interest (in %): "))
                        years = int(input("Enter time (in years): "))
                        print(f"Compound Interest: {mm.compound_interest(principal, rate, years):.2f}")     
                        print("=" * 25)

                        print()

                    elif sub_choice == 3:
                        angle = float(input("\nEnter angle in degrees: "))

                        result = mm.trigno(angle)
                        print(f"Sin = {result[0]:.2f}")
                        print(f"Cos = {result[1]:.2f}")
                        print(f"Tan = {result[2]:.2f}")
                        print("=" * 25)
                        print()

                    elif sub_choice == 4:
                        print("\n1. Area of Circle")
                        print("2. Area of Rectangle")
                        print("3. Area of Triangle")

                        shape_choice = int(input("\nEnter your choice: "))
                        if shape_choice == 1:
                            radius = float(input("Enter Radius: "))
                            print(f"Area of Circle: {mm.area_circle(radius):.2f}")

                        elif shape_choice == 2:
                            length = float(input("Enter length: "))
                            width = float(input("Enter width: "))
                            print(f"Area of Rectangle: {mm.area_rectangle(length,width):.2f}")

                        elif shape_choice == 3:
                            base = float(input("Enter base: "))
                            height = float(input("Enter height: "))
                            print(f"Area of Triangle: {mm.area_triangle(base,height):.2f}")

                        else:
                            print("Invalid choice!")
                        print("=" * 25)
                        print()

                    elif sub_choice == 5:
                        try:
                            number = float(input("\nEnter a number: "))
                            result = mm.logarithm(number)

                            if result is None:
                                print("Logarithm needs a number greater than 0!")
                            else:
                                print(f"Log10: {result:.2f}")
                        except ValueError:
                            print("Please enter a valid number!")
                        print("=" * 25)
                        print()

                    elif sub_choice == 6:        
                        print()
                        break

                    else:
                        print("Invalid choice. Please enter valid choice!")
                        print()


            case 3:
                while True:
                    print("\nRandom Data Generation:")
                    print("1. Generate Random Number")
                    print("2. Generate Random List")
                    print("3. Create Random Password")
                    print("4. Generate Random OTP")
                    print("5. Random Sampling")
                    print("6. Dice Game")                    
                    print("7. Back to Main Menu")

                    try:
                        sub_choice = int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input. Please enter a number!")
                        continue

                    if sub_choice == 1:
                        low = int(input("Enter lowest number: "))
                        high = int(input("Enter highest number: "))

                        print("Random number:",rm.random_number(low,high))
                        print("=" * 25)
                        print()

                    elif sub_choice == 2:
                        size = int(input("Enter list size: "))
                        low = int(input("Enter minimum number: "))
                        high = int(input("Enter maximum number: "))

                        result = rm.random_list(size,low,high)
                        print("Random List:",result)
                        print("=" * 25)
                        print()

                    elif sub_choice == 3:
                        length = int(input("Enter password length: "))
                        print("Generated password:",rm.random_password(length))
                        print("=" * 25)
                        print()

                    elif sub_choice == 4:
                        print("Generated OTP:",rm.random_otp())
                        print("=" * 25)
                        print()

                    elif sub_choice == 5:
                        names = ["Amit", "Riya", "Sam", "Neha", "Dev", "Isha"]
                        print("\nDataset:", names)

                        try:
                            count = int(input("How many to pick? "))
                            if 1 <= count <= len(names):
                                print("Sample:", rm.random_sample(names, count))
                            else:
                                print(f"Pick a number between 1 and {len(names)}!")
                        except ValueError:
                            print("Please enter a valid number!")
                        print("=" * 25)
                        print()

                    elif sub_choice == 6:
                        you, computer, result = rm.dice_game()
                        print(f"\nYou rolled: {you}")
                        print(f"Computer rolled: {computer}")
                        print(result)
                        print("=" * 25)
                        print()

                    elif sub_choice == 7:        
                        print()
                        break
                    else:
                        print("Invalid choice. Please enter valid choice!")
                        print()

            case 4:
                print("\nGenerate Unique Identifiers:")
                new_id = uuid.uuid4()
                print("Generated UUID:",new_id)
                fo.append_file("toolkit_log.txt",f"UUID generated: {new_id}")
                print("=" * 25)
                print()

            case 5:
                while True:
                    print("\nFile Operations:")
                    print("1. Create a new file")
                    print("2. Write to a file")
                    print("3. Read from a file")
                    print("4. Append to a file")
                    print("5. Back to Main Menu")

                    try:
                        sub_choice = int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input. Please enter a number!")
                        continue
                    
                    if sub_choice == 1:
                        name = input("\nEnter file name: ")
                        print(fo.create_file(name))
                        print("=" * 25)
                        print()

                    elif sub_choice == 2:
                        name = input("\nEnter file name: ")
                        data = input("Enter data to write: ")
                        print(fo.write_file(name,data))
                        print("=" * 25)
                        print()

                    elif sub_choice == 3:
                        name = input("Enter file name: ")
                        print("File content:")
                        print(fo.read_file(name))
                        print("=" * 25)
                        print()

                    elif sub_choice == 4:
                        name = input("\nEnter file name: ")
                        data = input("Enter data to append: ")
                        print(fo.append_file(name,data))
                        print("=" * 25)
                        print()

                    elif sub_choice == 5:
                        print()
                        break

                    else:
                        print("Invalid choice. Please enter valid choice!")
                        print()

            case 6:
                print("\nExplore Module Attributes:")
                name = input("Enter module name to explore: ")

                result = em.explore(name)

                if result is None:
                    print("Module not found!")
                else:
                    print(f"Available Attributes in {name} module:")
                    print(result)
                print("=" * 25)
                print()

            case 7:
                print()
                print("=" * 25)
                print("Thank you for using the Multi-Utility Toolkit!")
                print("=" * 25,"\n")
                break

            case _:
                print("Invalid choice. Please enter valid choice!")

if __name__ == "__main__":                  
    main()