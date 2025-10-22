class student:

    def __init__(self, name):
        self.__name = name
        self.__grades = {}

    def add_grade(self, subject, score):
        if score >= 0 and score<=100:
            print("score not valid!")
        else:
            self.__grades[subject] = score
            print("Score has been added")

    def calculate_gpa(self):
        sum = 0
        index = 0
        for value in self.__grades.values():
            sum += value
            index += 1
        avg = sum/index
        return avg
    
    def get_info(self):
        average = self.calculate_gpa()
        name = self.__name
        print("Student's Info:")
        print(f"Name: {name}")
        print(f"Average: {average}")
