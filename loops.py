num = input("Enter a number: ")

# Remove negative sign if present
num = num.lstrip('-')

# Count digits
count = len(num)

print("Number of digits:", count)

num = int(input("Enter a number: "))
reversed_num = 0

while num != 0:
   # 1. Get the last digit using modulo
   digit = num % 10
   #

   for num in range(2, 101):
       is_prime = True

       for i in range(2, num):
           if num % i == 0:
               is_prime = False
               break

       if is_prime:
           print(num)

   # 2. Append the digit to reversed_num
   reversed_num = reversed_num * 10 + digit

   # 3. Remove the last digit from the original number
   num //= 10

print("Reversed Number:", reversed_num)

num = int(input("enter a number"))
for i in range(1,10):
    digit=digit*10+i
print(num,end="")


