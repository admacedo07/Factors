"""
This program checks if the number you inserted is factorable
"""
while True:#Keep looping until the exit command is executed
    try:
        div = []#Where all of the number's factors will go into.
        num = int(input("Enter an integer and I'll give its factors. \nEnter 1 or less to exit: "))#Where the number is entered
        if num <= 1:#Exit the program if the number is less than or is 1
            print("Goodbye")
            break
        for i in range(1, num):
            rem = num % i#Starts dividing by every integer less than its value except 0
            if rem == 0:
                div.append(i)#Filters anything that didn't have a remainder into the factors list
        div.remove(1)#Anything is divisible by 1 so get rid of 1 in the list
        if div != []:#If the list IS NOT empty, show all the numbers that went in as the input's factors
            print(f"\n{num} is divisible by these: \n{div}\n")
        elif div == []:#If the list IS empty, say it's a prime number
            print(f"\n{num} is a prime number, it cannot be divided evenly.\n")
    except ValueError:#If you entered anything other than an integer
        print("\nINVALID INPUT, TRY AGAIN\n")

