valid = False
while not valid:
    try:
        n = int(input("Enter a positive integer: "))
        while n%2==0:
            print("BYE BYE!")
            
        valid = True
    except ValueError:
        print("INVALID!")