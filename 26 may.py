
class Aeroplane:
    # Class Variable
    company = "Boeing"

    def __init__(self, model, capacity, fuel):
        # Instance Variables
        self.model = model
        self.capacity = capacity

        # Protected Instance Variable
        self._fuel = fuel

        # Private Instance Variable
        self.__engine_status = "OFF"

    # Instance Method
    def fly(self):
        print(f"{self.model} is flying.")

    # Class Method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Property Method
    @property
    def fuel(self):
        return self._fuel

    # Protected Instance Method
    def _check_fuel(self):
        print(f"Available fuel: {self._fuel} liters")

    # Private Instance Method
    def __start_engine(self):
        self.__engine_status = "ON"
        print("Engine Started")

    # Public Method to access private method
    def start(self):
        self.__start_engine()

    def display(self):
        print(
            f"Model                : {self.model}\n"
            f"Capacity             : {self.capacity}\n"
            f"Protected Variable   : {self._fuel}\n"
            f"Private Variable     : {self.__engine_status}\n"
        )


# Object Creation
plane1 = Aeroplane("Boeing 747", 416, 50000)

# Instance Method
plane1.fly()

# Property Method
print("Fuel:", plane1.fuel)

# Protected Method
plane1._check_fuel()

# Private Method Access through Public Method
plane1.start()

# Display Details
plane1.display()

# Class Method
Aeroplane.change_company("Airbus")
print("Company:", Aeroplane.company)




class CricketTeam:
    # Class Variable
    sport = "Cricket"

    def __init__(self, team_name, captain, players):
        # Instance Variables
        self.team_name = team_name
        self.captain = captain

        # Protected Variable
        self._players = players

        # Private Variable
        self.__team_rank = 1

    # Instance Method
    def team_info(self):
        print(f"Team Name : {self.team_name}")
        print(f"Captain   : {self.captain}")

    # Class Method
    @classmethod
    def change_sport(cls, new_sport):
        cls.sport = new_sport

    # Property Method
    @property
    def players(self):
        return self._players

    # Protected Method
    def _show_players(self):
        print("Players:", self._players)

    # Private Method
    def __show_rank(self):
        print("Team Rank:", self.__team_rank)

    # Public Method to Access Private Method
    def display_rank(self):
        self.__show_rank()

    def display(self):
        print(
            f"Team Name          : {self.team_name}\n"
            f"Captain            : {self.captain}\n"
            f"Protected Variable : {self._players}\n"
            f"Private Variable   : {self.__team_rank}\n"
        )


# Object Creation
team1 = CricketTeam(
    "India",
    "Rohit Sharma",
    ["Virat", "Gill", "Hardik", "Bumrah"]
)

# Instance Method
team1.team_info()

# Property Method
print("Players:", team1.players)

# Protected Method
team1._show_players()

# Private Method Access through Public Method
team1.display_rank()

# Display All Details
team1.display()

# Class Variable
print("Sport:", CricketTeam.sport)

# Class Method
CricketTeam.change_sport("T20 Cricket")
print("Updated Sport:", CricketTeam.sport)

#
#
#
#
#
#
# class Hotel:
#     def __init__(self, name, grade, location):
#         self.name = name
#         self.grade = grade
#         self.location = location
#         self._prot_variable="_prot_variable"
#         self._private_variable="_private_variable"
#
#     def get_hotel(self):
#         return f"{self.name} {self.grade} {self.location} {self._prot_variable} {self._private_variable}"
#     def inst_method(self):
#         return f"{self.name} {self.grade} {self.location}\n"

#
#
#
#
#
#
# class Laptop:
#     company=dell
#     def __init__(self,model,price):
#         self.model = model
#         self.price = price
#         self._password=easy@123
#         self_prot_variable="_protected variable"
#         self_private_variable="private variable"
#
#     def get_Laptop_details(self):
#         return f"model is {self.model} , price is {self.price}"
#     def inst_method(self):
#         return f"instance variable   : {self.model} : {self.price}"
#                f"{self.company} : {self.price}"
#                f"class method : {self.class_meth()} {Laptop_class_meth()} \n"
#                f"property method : {self.property_meth()}"
#                f"protected variable : {self.protected_var()}"
#                f"private variable : {self.private_var()}
#
#
#
#
#     @classmethod
#     def class_meth(cls):
#         return f"class method : {cls.__name__}"
#
#     @property
#     def protected_var(self):
#         return f"protected variable"
#     @property
#     def private_var(self):
#
#
#
#
#
#
#
#     dell_0bj= Laptop(model="dell new gen5",price=55000)
#
#     print(dell_0bj.inst_method())
#     print(dell_0bj.prop_meth())
#     print(dell_obj.prot_meth())
#     print(dell_obj.private_meth())
#     print(dell_obj.class_meth())
#     print(dell_obj.model)


class ClassName:
    class_var="class variable"
    def __init__(self,ins_var):
        self.ins_var = ins_var
        self._prot_var="prot var"
        self._private_var="__private var"

    def instance_method(self):
        return"from the instance method"

    def another_ins_meth(self):
        return  (f"instance variable   : {self.ins_var}\n"
                 f"class variable   : {self.class_var} {ClassName.class_var}\n"
                 f"protected variable: {self._prot_var}\n"
                 f"__private variable: {self._private_var}"
                 f"prop meth         : {self.prop_meth} \n"
                 f"instance method   : {self.instance_method}\n"
                 f"static method   : {self.static_method}")
    @classmethod
    def class_meth(cls):
        return f"class variable : {cls.class_var}"

    @property
    def protected_var(self):
        return f"protected variable"

    @staticmethod
    def static_method():
        return f"static method"

    def _prot_ins_meth(self):
        return "from _protected instance method"

    def __private_ins_meth(self):
        return "from __private instance method"

obj = ClassName("instance variable")
print(obj.ins_var)
print(obj.class_var)
print(ClassName.class_var)
print(obj.protected_var)
print(obj.instance_method())
print(obj.class_meth())
print(obj.static_method())
print(ClassName.static_method())
print(obj._prot_ins_meth())


























