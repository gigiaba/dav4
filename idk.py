class Student:
    def __init__(self, name, age, subjects):
        self.name = name
        self.age = age
        self.subjects = subjects

    def add_subject(self, subject):
        self.subjects.append(subject)

    def get_info(self):
        return f"{self.name} is {self.age} and studies: {', '.join(self.subjects)}"


students = []

alice = Student("Alice", 15, ["Math", "Science"])
students.append(alice)

bob = Student("Bob", 16, ["Math", "Art"])
mari = Student("Mari", 14, ["Robotics", "Science"])
luka = Student("Luka", 15, ["Debate", "History"])

students.extend([bob, mari, luka])

print(len(students))

name_to_delete = "Mari"
students = [s for s in students if s.name != name_to_delete]

print(len(students))


grades = {}

grades["Alice"] = 9
grades["Bob"] = 7
grades["Luka"] = 10

grades["Bob"] = 8

print(grades["Bob"])

for name, grade in grades.items():
    print(f"{name} → {grade}")


schedule = ("Math", "Lunch", "Science", "Gym")

print(schedule[1])

try:
    schedule[1] = "Break"
except TypeError as e:
    print(e)


classes = {"Robotics", "Debate", "Art"}

classes.add("Math")
classes.add("Art")

print(classes)

print("Robotics" in classes)

morning_classes = {"Robotics", "Math", "Gym"}
afternoon_classes = {"Debate", "Math", "Art"}

common = morning_classes & afternoon_classes
print(common)
