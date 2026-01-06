from django.contrib import admin
from .models import LearningProgress, StudyRecord


@admin.register(LearningProgress)
class LearningProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'lesson', 'progress_percentage', 'is_completed', 'last_watched_at')
    list_filter = ('is_completed', 'last_watched_at')
    search_fields = ('user__username', 'lesson__title')
    raw_id_fields = ('user', 'lesson')


@admin.register(StudyRecord)
class StudyRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'study_date', 'study_duration', 'lessons_completed')
    list_filter = ('study_date',)
    search_fields = ('user__username', 'course__title')
    raw_id_fields = ('user', 'course')

