class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def compute_tuition(self):
        rates = {
            "I": 250,
            "O": 500,
            "X": 800,
            "G": 250
        }

        tuition = self.credits * rates[self.district_code]
        return tuition


student1 = Student("John", "Smith", "I", 12)
student2 = Student("Jane", "Brown", "O", 12)
student3 = Student("James", "Wilson", "X", 12)
student4 = Student("Mary", "Jones", "G", 12)

students = [student1, student2, student3, student4]

for student in students:
    print("Student:", student.first_name, student.last_name)
    print("District code:", student.district_code)
    print("Enrolled credits:", student.credits)
    print("Tuition owed: $", format(student.compute_tuition(), ".2f"))
    print()
