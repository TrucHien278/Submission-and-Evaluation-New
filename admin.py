from django.contrib import admin
# Yêu cầu import 7 classes, ví dụ:
from .models import Course, Lesson, Instructor, Learner, Question, Choice, Submission

class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 4

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 2

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question_text', 'course', 'grade']

class LessonAdmin(admin.ModelAdmin):
    # Thêm QuestionInline vào Lesson (nếu Question liên kết với Lesson)
    # Hoặc tuỳ thuộc vào cấu trúc của bạn. Nếu Question liên kết với Course, 
    # hãy thêm nó vào CourseAdmin thay vì LessonAdmin.
    list_display = ['title', 'course']

# Đăng ký các model
admin.site.register(Course)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission)
admin.site.register(Instructor)
admin.site.register(Learner)