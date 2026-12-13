import re
#
# text = "Python slfhskl slkfhls lksjlfkj"
#
# result = re.search("easy", text)
#
# print(result.group())



#
#
email = "abc123@gmail.com"

pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")




