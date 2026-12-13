#Write a Python program demonstrating single inheritance.
class Car:
    def meth_Car(self):
        return "BMw car"

class Engine(Car):
    def meth_Engine(self):
        return "FROM THE ENGINE"

obj=Engine()
print(obj.meth_Engine())
print(obj.meth_Car())









#Write a Python program demonstrating multilevel inheritance.

class Car:
    def meth_Car(self):
        return "from the car"

class Engine(Car):
    def meth_Engine(self):
        return "from the engine"

class Gear(Engine) :
    def meth_Gear(self):
        return "from the gear"

Obj_Gear=Gear()
print(Obj_Gear.meth_Gear())
print(Obj_Gear.meth_Car())
print(obj.meth_Engine())

obj_Gear=Gear()
print(obj_Gear.meth_Gear())
print(obj_Gear.meth_Car())


#Write a Python program demonstrating hierarchical inheritance.

class IG:
    def meth_ig(self):
        return "from IG"
class DIG(IG):
    def meth_DIG(self):
        return "from DIG"
class SSP(IG):
    def meth_SSP(self):
        return "from SSP"
class DSP(DIG,SSP):
    def meth_DSP(self):
        return "from DSP"
Obj=DSP()
print(Obj.meth_DSP())



#Write a Python program demonstrating multiple inheritance.

class Cheif_minister:
      def meth_cheif_minisiter(self):
          return "from the cheif minister"

class Dept_minister:
      def meth_dept_minister(self):
          return"from the dept_minister"

class Mla(Cheif_minister, Dept_minister):
       def meth_Mla(self):
        return f"from the mla"

obj = Mla()
obj_cm= Cheif_minister()
print(obj.meth_cheif_minisiter())
print(obj.meth_dept_minister())
print(obj.meth_Mla())


#Write a program to show method overriding in inheritance.

class Bank_account:
    def bank(self):
        return " from the bank_account"
    def Zero_balance_account(self):
        return "from the zero_balance_account"



class Saving_account(Bank_account):
    def meth_saving_account(self):
        return"from the saving_account"
    def bank(self):
        return"from the bank_account opening"

class Current_account(Bank_account):
      def meth_current_account(self):
          return "from the current_account"
bank_obj=Saving_account()
print(bank_obj.bank())
print(bank_obj.Zero_balance_account())


current_obj=Current_account()
print(current_obj.bank())


#Write a Python program to demonstrate runtime polymorphism? Write a Python program to
#demonstrate constructor overriding.









