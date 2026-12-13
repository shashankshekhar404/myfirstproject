#Write a Python program demonstrating multiple inheritance.

class Cheif_minister:
      def meth_cheif_minsiter(self):
          return "from the cheif minister"

class Dept_minister:
      def meth_dept_minister(self):
          return"from the dept_minister"

class Mla(Cheif_minister, Dept_minister):
       def meth_Mla(self):
        cm = self.meth_cheif_minsiter()
        return f"from the mla"

obj = Mla()
print(obj.meth_cheif_minsiter())
print(obj.meth_dept_minister())
print(obj.meth_Mla())



class A:
    def meth_a(self):
        return "from class a"
class B(A):
    def meth_b(self):
        return"from class b"
class C(B):
    def meth_c(self):
        return "from class c"

class D(C,B):
    def meth_d(self):
        return "from class d"

obj = D()
print(obj.meth_d())
print(obj.meth_b())
print(obj.meth_c())
print(obj.meth_a())


#hieraricahl inheritance+ mulitipleinheritance


class A:
    def meth_a(self):
        return "from the class a"

class B(A):
    def meth_b(self):
        return "from class b"

class C(A):
    def meth_c(self):
        return "from class c"

class D(B,C):
    def meth_D(self):
        return"from the class d"

obj =D()
print(obj.meth_b())
print(obj.meth_c())
print(obj.meth_a())




#Create a class Employee and inherit Manager from it. Add additional features in Manager.

class Employee:
    def __init__(self,emp_id,dept):
        self.emp_id=emp_id
        self.dept=dept

    def display_manager(self):
        print("emp_id is"," emp_id")
        print("dept is  ,dept")

class Manager(Employee):
     def __init__(self, name, emp_id, dept):
         super().__init__(emp_id, dept)
         self.name=name

employee2=Manager("sohan",454457,"IT")
employee2.display_manager()












