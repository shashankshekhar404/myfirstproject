# #online shopping system:
#
#
class Product:
    def __init__(self, product_name, price, stock):
        self.product_name = product_name
        self.price = price
        self.stock = stock

    def purchase(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            total = quantity * self.price
            print(f"Purchased {quantity} {self.product_name}(s)")
            print("Total Amount =", total)
        else:
            print("Insufficient Stock")

    def display(self):
        print("\nProduct Details")
        print("Product Name :", self.product_name)
        print("Price :", self.price)
        print("Stock :", self.stock)


class DiscountProduct(Product):
    def apply_discount(self, percent):
        discount = (self.price * percent) / 100
        self.price -= discount
        print(f"\n{percent}% discount applied.")
        print("New Price =", self.price)


# Main Program
name = input("Enter Product Name: ")
price = float(input("Enter Price: "))
stock = int(input("Enter Stock: "))

p = DiscountProduct(name, price, stock)

print("\nOriginal Product Details")
p.display()

discount = float(input("\nEnter Discount Percentage: "))
p.apply_discount(discount)

quantity = int(input("\nEnter Quantity to Purchase: "))
p.purchase(quantity)

print("\nUpdated Product Details")
p.display()

d = {
    "Rahul": "Python",
    "Aman": "Java",
    "Priya": "Python",
    "Sneha": "SQL",
    "Rohan": "Java"
}

result = {}

for key, value in d.items():
    if value not in result:
        result[value] = []
    result[value].append(key)

print(result)

ls = [11, 8, 5, 2, 14, 9, 6, 7]

even = []
odd = []

for i in ls:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

result = even + odd
print(result)



words = ["Interview", "Internet", "Internal", "Interval"]

prefix = words[0]

for word in words[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]

print(prefix)



with open("input.txt", "r") as f:
    lines = f.readlines()

with open("output.txt", "w") as f:
    for line in reversed(lines):
        f.write(line)

print("Content written in reverse order.")


def validate_password(password):
    if len(password) < 8:
        raise ValueError("Password length must be at least 8 characters.")
    print("Valid Password")

try:
    pwd = input("Enter password: ")
    validate_password(pwd)
except ValueError as e:
    print(e)



s = "aabccccccaaa"

result = ""
count = 1

for i in range(len(s) - 1):
    if s[i] == s[i + 1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1

result += s[-1] + str(count)

print(result)

d = {'b': 3, 'a': 1, 'c': 2}

result = {}

for key in sorted(d):
    result[key] = d[key]

print(result)


d1 = {'a': 10, 'b': 20}
d2 = {'a': 5, 'c': 15}

result = d1.copy()

for key, value in d2.items():
    if key in result:
        result[key] *= value
    else:
        result[key] = value

print(result)


s = "hello_world"

words = s.split("_")

camel = words[0]

for word in words[1:]:
    camel += word.capitalize()

print(camel)

with open("input.txt", "r") as f:
    lines = f.readlines()

with open("output.txt", "w") as f:
    for line in reversed(lines):
        f.write(line)

print("File written successfully.")



d = {"a": "10", "b": "20"}

try:
    key = input("Enter key: ")
    value = int(d[key])
    print("Value:", value)
except KeyError:
    print("KeyError: Key does not exist.")