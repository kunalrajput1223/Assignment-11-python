def ChkPrime(No):
    if No <= 1:
        print("Not Prime Number")
    else:
        for i in range(2, No):
            if No % i == 0:
                print("Not Prime Number")
                break
        else:
            print("Prime Number")

ChkPrime(11)