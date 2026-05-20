from django.db import models


# =========================
# COURSE MODEL
# =========================
class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.code})"


# =========================
# STUDENT MODEL
# =========================
class Student(models.Model):
    name = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} - {self.registration_number}"


# =========================
# UNIT MODEL
# =========================
class Unit(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.code})"


# =========================
# STUDENT RESULT MODEL
# =========================
class StudentUnitResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE)

    assignment = models.FloatField(default=0)
    cat = models.FloatField(default=0)
    exam = models.FloatField(default=0)

    def total(self):
        return self.assignment + self.cat + self.exam

    def grade(self):
        total = self.total()
        if total >= 70:
            return "A"
        elif total >= 60:
            return "B"
        elif total >= 50:
            return "C"
        elif total >= 40:
            return "D"
        else:
            return "F"

    def __str__(self):
        return f"{self.student.name} - {self.unit.code}"