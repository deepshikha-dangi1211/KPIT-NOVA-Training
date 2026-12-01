class Student:
    college = "TIT Bhopal"  # Class attribute

    def __init__(self, name, age):
        self.name = name    # Instance attributes
        self.age = age


s1 = Student("Rahul", 21)

print(s1.name)
print(s1.age)
print(s1.college)