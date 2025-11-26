#take input from the user
num= int(input("Enter a three digit number :"))
sum=0
temp=num
while temp> 0:
    digit = temp % 10
    sum += digit**3
    temp//=10
if num == sum:
        print(num,"is the armstronng number")
else:
        print(num,"Is not an armstrong number")