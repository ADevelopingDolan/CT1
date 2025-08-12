def main():
    num1 = 1
    num2 = 1
    while True:
        try:
            mode = int(input("Enter 1 to Add/Subtract, Enter 2 to Multiply/Divide:"))
            if mode == 1 or mode == 2:
                break
            else:
                print("Invalid input. Try again")
        except ValueError:
            print("Invalid input. Try again")
    
    while True:
        try:
            num1 = int(input("Enter the first number:"))
            break
        except ValueError:
            print("Invalid input. Try again")
    
    while True:
        try:
            num2 = int(input("Enter the second number:"))
            if mode == 2 and num2 == 0:
                print("Cannot divide by 0. Try again")
            else:
                break
        except ValueError:
            print("Invalid input. Try again")
    
    if mode == 1:
        print("After Adding: "  + str(num1 + num2))
        print("After Subtracting: " + str(num1 - num2))
    if mode == 2:
        print("After Multiplying: "  + str(num1 * num2))
        print("After Dividng: "  + str(num1 / num2))
    
    rerun = input("Would you like to go again? (Y/N):")
    if rerun == "Y" or rerun == "y":
        print("Rerunning!")
        main()
        exit()
    if rerun == "N" or rerun == "n":
        print("Closing!")
        exit()
    else:
        print("Invalid input, closing regardless!")
        exit()

        


if __name__ == "__main__":
    main()