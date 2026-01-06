from django.db import models
from django.contrib.auth import get_user_model
from courses.models import Course, Lesson

User = get_user_model()


class LearningProgress(models.Model):
    """学习进度"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='learning_progress', verbose_name='用户')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='progress', verbose_name='课时')
    progress_percentage = models.PositiveIntegerField(default=0, verbose_name='进度百分比')
    watched_duration = models.PositiveIntegerField(default=0, help_text='已观看时长（秒）', verbose_name='已观看时长')
    is_completed = models.BooleanField(default=False, verbose_name='是否完成')
    last_watched_at = models.DateTimeField(auto_now=True, verbose_name='最后观看时间')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '学习进度'
        verbose_name_plural = '学习进度'
        unique_together = ('user', 'lesson')
        ordering = ['-last_watched_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.lesson.title} ({self.progress_percentage}%)"
    
    def update_progress(self, watched_duration, total_duration):
        """更新学习进度"""
        if total_duration > 0:
            self.progress_percentage = min(100, int((watched_duration / total_duration) * 100))
            self.watched_duration = watched_duration
            self.is_completed = self.progress_percentage >= 90  # 90%以上视为完成
            self.save()


class StudyRecord(models.Model):
    """学习记录（每日学习统计）"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='study_records', verbose_name='用户')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='study_records', verbose_name='课程')
    study_date = models.DateField(verbose_name='学习日期')
    study_duration = models.PositiveIntegerField(default=0, help_text='学习时长（分钟）', verbose_name='学习时长')
    lessons_completed = models.PositiveIntegerField(default=0, verbose_name='完成课时数')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '学习记录'
        verbose_name_plural = '学习记录'
        unique_together = ('user', 'course', 'study_date')
        ordering = ['-study_date']
    
    def __str__(self):
        return f"{self.user.username} - {self.course.title} - {self.study_date}"

