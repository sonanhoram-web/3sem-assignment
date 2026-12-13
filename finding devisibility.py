print("______To know if the numbers given are divisible or not______")

number=int(input("enter your number:"))
num=int(input("enter the second number:"))
div=number/num


if number%num==0:
    print("They are devisible.",div)
else:
    print( "They are not devisible.")