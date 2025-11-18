#parent class
class Person(object):
    #init__ is known as the constructor
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print("Name:", self.name)
        print("ID Number:", self.idnumber)
#child class
class Employee(Person):
    def __init__(self, name, idnumber, salary, post):
        #invoking the __init__ of the parent class
        Person.__init__(self, name, idnumber)
        self.salary = salary
        self.post = post
    def show(self):
        print("Salary:", self.salary)
        print("Post:", self.post)

a = Employee("John", 886012, 200000, "Intern")
a.display()
a.show()
b = Person("Alice", 123456)
b.display()
