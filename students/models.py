# students/models.py
"""
from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True) # Use user as primary key
    roll_number = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=50) # Added for better display

    def __str__(self):
        return f"{self.roll_number} - {self.full_name}"

class SemesterResult(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='results')
    semester_number = models.IntegerField(choices=[(i, str(i)) for i in range(1, 7)]) # 1 to 6 semesters
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    # You could add more fields here, e.g.,
    # course_1_grade = models.CharField(max_length=5, blank=True, null=True)
    # course_2_grade = models.CharField(max_length=5, blank=True, null=True)
    # total_marks = models.IntegerField(null=True, blank=True)
    # You might even have a separate Course model and a ManyToMany relationship for detailed results.
    # For simplicity, let's just use GPA for now.

    # Example of a detailed result field (JSONField for complex data)
    # Requires PostgreSQL and Django 3.1+
    # from django.contrib.postgres.fields import JSONField
    # detailed_results = JSONField(null=True, blank=True) # Stores a dictionary of course results

class CourseResult(models.Model):
    semester_result = models.ForeignKey(SemesterResult, on_delete=models.CASCADE, related_name='course_grades')
    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20)
    grade = models.CharField(max_length=5) # e.g., A+, B-, C
    marks = models.IntegerField(null=True, blank=True)
    class Meta:
        unique_together = ('semester_result', 'course_code')

    def __str__(self):
        return f"{self.student.roll_number} - Sem {self.semester_number} Results"
    """

from django.db import models
from django.contrib.auth.models import User

# ... StudentProfile model (no changes) ...
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True) # Use user as primary key
    roll_number = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=50) # Added for better display

    def __str__(self):
        return f"{self.roll_number} - {self.full_name}"

class SemesterResult(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='results')
    semester_number = models.IntegerField(choices=[(i, str(i)) for i in range(1, 7)]) # 1 to 6 semesters
   
    # ... student and semester_number fields (no changes) ...
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ('student', 'semester_number')
        ordering = ['semester_number']

    def __str__(self):
        return f"{self.student.roll_number} - Sem {self.semester_number} Results"

    def calculate_gpa(self):
        total_grade_points = 0
        total_credit_hours = 0
        
        # Iterate through all related CourseResult objects for this semester
        for course_result in self.course_grades.all():
            grade_points = course_result.get_grade_points()
            total_grade_points += grade_points * course_result.credit_hours
            total_credit_hours += course_result.credit_hours

        if total_credit_hours > 0:
            calculated_gpa = total_grade_points / total_credit_hours
            # Round the GPA to two decimal places
            return round(calculated_gpa, 2)
        return 0.0

    def save(self, *args, **kwargs):
        # Calculate GPA before saving
        self.gpa = self.calculate_gpa()
        super().save(*args, **kwargs)

class CourseResult(models.Model):
    semester_result = models.ForeignKey(SemesterResult, on_delete=models.CASCADE, related_name='course_grades')
    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20)
    # Add a field for credit hours
    credit_hours = models.IntegerField(default=3) 
    grade = models.CharField(max_length=5)
    marks = models.IntegerField(null=True, blank=True)

    def get_grade_points(self):
        # This is a simple example. You might need a more complex system based on your institution's rules.
        if self.marks >= 90:
            return 4.0
        elif self.marks >= 80:
            return 3.0
        elif self.marks >= 70:
            return 2.0
        elif self.marks >= 60:
            return 1.0
        else:
            return 0.0
            
    class Meta:
        unique_together = ('semester_result', 'course_code')
        
    def __str__(self):
        return f"{self.semester_result.student.roll_number} - {self.course_code} - {self.grade}"