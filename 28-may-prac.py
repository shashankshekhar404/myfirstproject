
class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def running(self):
        return "running"

    def _breaking(self):
        return "breaking"

    def __accelerate(self):
        return "accelerating"

class Engine(Car):

    def gear(self):
        breaking = self._breaking()
        return f"engine {breaking}"

carObj = Car("TATA", "Seara")
engineObj = Engine("TATA", "Seara")
print(carObj.running())
print(carObj._breaking())
print(engineObj.gear())
# print(carObj.__accelerate)


# print all the even numbers b/w 1 to 100
class Even_number:

    def even_and_odd(self):
        for i in range(1,101):
            if i%2!=0:
                   print("odd number",i)
            else:
                 print("even number",i)


obj = Even_number()
obj.even_and_odd()








