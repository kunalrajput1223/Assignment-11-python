def ChkPalindrome(No):
    Original = No
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    if Original == Rev:
        print("Palindrome")
    else:
        print("Not Palindrome")

ChkPalindrome(121)