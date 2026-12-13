# dict1= {"rahul": "python","priya": "java","aman": "python","sneha": "sql","rohan": "java"}
# new_dict =dict()
# for k, v in dict1.items():
#     if v not in new_dict:
#         new_dict[v] = []
#
#     new_dict[v].append(k)
#
# print(new_dict)

# o/p {'python': ['rahul', 'aman'], 'java': ['priya', 'rohan'], 'sql': ['sneha']}

# ls=[11,8,5,2,14,9,6,7]
#
# eve_list=[]
# odd_list=[]
#
# for l in ls:
#     if l % 2==0:
#         eve_list.append(l)
#     else:
#         odd_list.append(l)
#
# print(eve_list + odd_list)

# o/p : [8, 2, 14, 6, 11, 5, 9, 7]

product = {"laptop":65000,"mouse":800,"keyboard":1500,"monitor":18000,"mobile":45000}
m=0
i=""
sec=0
for k,v in product.items():
    if v > m:
        sec=m
        m=v
        i=k
    elif v > sec:
        sec=v
        i=k

print("2nd max ",i,sec)


class Product:
    def __init__(self, product_name, price, stock):
        self.product_name = product_name
        self.price = price
        self.stock = stock

    def purchase(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            total = quantity * self.price
            print("Purchase Successful")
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
        self.price = self.price - (self.price * percent / 100)
        print(f"Discount Applied: {percent}%")
        print("New Price:", self.price)


# Create Product
p1 = Product("Laptop", 50000, 10)

# Create DiscountProduct
p2 = DiscountProduct("Mobile", 20000, 15)

# Apply Discount
p2.apply_discount(10)

# Purchase Quantity
p2.purchase(2)

# Display Updated Details
p2.display()



#Exceptional handling:
def validate_password(password):
    try:
        if len(password) < 8:
            raise ValueError("Password length must be at least 8.")

        if not any(ch.isupper() for ch in password):
            raise ValueError("Password must contain at least one uppercase letter.")

        if not any(ch.isdigit() for ch in password):
            raise ValueError("Password must contain at least one digit.")

        print("Password Accepted")

    except ValueError as e:
        print(e)


# Example
password = "python123"
validate_password(password)

#
# with open("input.txt", "r") as f:
#     lines = f.readlines()
#
# # Write in reverse order
# with open("output.txt", "w") as f:
#     for line in reversed(lines):
#         f.write(line)
#
# print("File copied in reverse order.")
#decorator:


def authorize(func):
    def wrapper(role):
        if role == "Admin":
            return func(role)
        else:
            print("Access Denied")
    return wrapper


@authorize
def delete_record(role):
    print("Record Deleted Successfully")


# Test Cases
delete_record("Student")
delete_record("Admin")


words = ["interview", "internet", "internal", "interval"]

prefix = words[0]

for word in words[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]
        if prefix == "":
            break

print(prefix)

# Write lines in reverse order
file2 = open("output.txt", "w")

for line in reversed():
    file2.write(line)

file2.close()

print("Content copied in reverse order.")
