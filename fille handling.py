f=open("data.txt", "r")as f:
data=f.read()
print(data)
data2=f.read()
print("second data", data2)



with open("sample3.text","a") as f:
print(f.tell())
f..write("this is ferilion labs")