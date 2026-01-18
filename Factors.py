"""
This program checks if the number you inserted is factorable
"""
while True:
    try:
        div = []
        num = int(input("Enter an integer and I'll give its factors. \nEnter 1 or less to exit: "))
        if num <= 1:
            print("Goodbye")
            break
        for i in range(1, num):
            rem = num % i
            if rem == 0:
                div.append(i)
        div.remove(1)
        if div != []:
            print(f"\n{num} is divisible by these: \n{div}\n")
        elif div == []:
            print(f"\n{num} is a prime number, it cannot be divided evenly.\n")
    except ValueError:
        print("\nINVALID INPUT, TRY AGAIN\n")
