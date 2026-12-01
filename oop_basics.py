class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Parth", 18)
student2 = Student("Rahul", 19)
student3 = Student("Aman", 20)

print(student1.name, student1.age)
print(student2.name, student2.age)
print(student3.name, student3.age)