from django.contrib import admin
from .models import Professor, Student, Semester, Course, Assignment, Submission

admin.site.register(Professor)
admin.site.register(Student)
admin.site.register(Semester)
admin.site.register(Course)
admin.site.register(Assignment)
admin.site.register(Submission)
