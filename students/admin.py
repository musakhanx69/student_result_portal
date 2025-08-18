# students/admin.py
from django.contrib import admin
from .models import StudentProfile, SemesterResult, CourseResult

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'full_name', 'user')
    search_fields = ('roll_number', 'full_name', 'user__username')
    raw_id_fields = ('user',)

class CourseResultInline(admin.TabularInline):
    model = CourseResult
    extra = 1

@admin.register(SemesterResult)
class SemesterResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'semester_number', 'gpa')
    list_filter = ('semester_number',)
    search_fields = ('student__roll_number', 'student__full_name')
    raw_id_fields = ('student',)
    # This is the crucial line:
    inlines = [CourseResultInline]