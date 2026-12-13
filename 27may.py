class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self._prot_ins_variable="_protected variable"
        self.private_ins_variable="private variable"

        def get_Student_details(self):
            return f"name is {self.name}, age is {self.age}"

        def inst_meth(self):
            return(f"instance variables  : {self.name}, {self.age}")
                   f"instance method     : {self.get_Student_details()}"
                   f"class methods       : {self.class_meth()} {Student.class_meth()}"
                   f"prop methods       : {self.prop_meth()}"

        @classmethod
         def class_meth(cls):
             return f"class {cls.__name__}:"

         @property
         def protected_meth(self):
             return "from property decorator method"

         def prop_meth(self):
             return "from _prot_ meth"

         def __private_meth(self):
             return "from _private_ meth"


         Rohan_obj =Student(name="Rohan",age=20)

          print(Rohan_obj.inst_meth())
          Print(Rohan_obj.prot_varaible)
          print(Rohan_obj.class_meth())
          print(Rohan_obj.prop_meth())


