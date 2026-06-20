class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def get_grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        else:
            return "F"
    def introduce(self):
        print(f"안녕하세요. 저는 {self.name}이고 점수는 {self.score}점입니다.")
    def is_pass(self):
        if self.score>=70:
            return True
        else:
            return False
