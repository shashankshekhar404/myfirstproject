st="hellopython"
for i in range(len(st)):
    print("total number of character" ,i)


#Write a Python program using super() to call parent class constructor.
 class Dm:
     def __init__(self,admin,collection_tax):
         self.admin=admin
         self.collection_tax=collection_tax


class SDO(Dm):
    def __init__(self, admin, collection_tax, area):
        super().__init__(admin, collection_tax)
        self.area = area


s = SDO("Amit", 5000, "Bangalore")

print(s.admin)
print(s.collection_tax)
print(s.area)










class A:
    def meth_a(self):
        return "from the class a"

class B:
    def meth_b(self):
        return "from class b "

class C(A,B):
    def meth_c(self):
        return "from class c"

obj=C()
print(obj.meth_c())
print(obj.meth_a())
print(obj.meth_b())



#mulltilevel:
class A:
    def meth_a(self):
        return"from class a"
class B(A):
    def meth_b(self):
        return" from class b"

class C(B):
    def meth_c(self):
        return "from class c"

Obj_c=C()
print(obj.meth_c())
print(obj.meth_a())
print(obj.meth_b())



#hierarichal:

class A:
     def meth_a(self):
         return"from class a"


class B(A):
    def meth_b(self):
        return "from class b"

class C(A):
    def meth_c(self):
        return "from class c"

obj_c=C()
print(obj.meth_c())
print(obj.meth_a())

obj_B=B()
print(obj.meth_b())
print(obj.meth_a())