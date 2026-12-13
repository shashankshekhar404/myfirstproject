from _pyrepl import keymap

#.Compress String Problem: replace repeating characters in String with their count.
#input: "aabcccbcaaa"
#Expected Output: "a5b2c4".

text = "aabcdccbcaaa"
freq = {}
for ch in text:
    if ch not in freq:
        freq[ch] = 1
    else:
        freq[ch] += 1
print(freq)
result = ""
for key, value in freq.items():
    result += key + str(value)

print(result)


# 2. Debug a program that crashes due to division by zero and Modify code to handle the error safely.

a = 10
b = 0

try:
    result = a // b
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")


s = "Hello, world!"
result = ""

for ch in s:
    if ch not in ",.!?;:'\"":
        result += ch

print(result)


from itertools import permutations

s = "abc"

result = []

for p in permutations(s):
    result.append("".join(p))

print(result)



numbers = [1, 2, 4, 6, 5, 3]

for i in range(len(numbers)):
    for j in range(len(numbers) - 1 - i):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print(numbers)


lst = [1, 2, 2, 3, 4, 4, 5]

distinct = set(lst)

print(len(distinct))


class Movie:
    def __init__(self, movie_name, ticket_price):
        self.movie_name = movie_name
        self.ticket_price = ticket_price

    def show_details(self):
        print("Movie Name:", self.movie_name)
        print("Ticket Price:", self.ticket_price)


class VIPMovie(Movie):
    def __init__(self, movie_name, ticket_price):
        super().__init__(movie_name, ticket_price)

    def book_vip_ticket(self):
        print("VIP Ticket Booked Successfully!")


v = VIPMovie("Pushpa 2", 300)
v.show_details()
v.book_vip_ticket()



def is_valid_pan(pan):
    if len(pan) != 10:
        return False

    if not pan[:5].isalpha():
        return False

    if not pan[5:9].isdigit():
        return False

    if not pan[9].isalpha():
        return False

    return True


pan = input("Enter PAN Number: ")

if is_valid_pan(pan):
    print("Valid PAN Number")
else:
    print("Invalid PAN Number")


#Write a Python program to calculate the average of all values in a dictionary.
d = {'a': 10, 'b': 20, 'c': 30}
total =0
average=0
for value in d.items():
    total+=value
    average= total/len(d)
print("average=", average)



d = {'a': 10, 'b': 20, 'c': 30}
rev={}
for key ,value in d.items():
    rev[value]=key
print(rev)







