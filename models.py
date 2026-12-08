class Student:
    def __init__(self, name, course, prelim, midterm, finals):
        self.name = name
        self.course = course
        self.prelim = prelim
        self.midterm = midterm
        self.finals = finals
        self.final_grade = GradeBook.calculate_final(prelim, midterm, finals)
        self.remarks = GradeBook.get_remarks(self.final_grade)


class GradeBook:
    @staticmethod
    def calculate_final(prelim, midterm, finals):
        return round((prelim * 0.30) + (midterm * 0.30) + (finals * 0.40), 2)

    @staticmethod
    def get_remarks(final_grade):
        return "Passed" if final_grade >= 75 else "Failed"
