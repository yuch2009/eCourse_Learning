from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils.text import slugify

User = get_user_model()


class Category(models.Model):
    """课程分类"""
    name = models.CharField(max_length=100, verbose_name='分类名称')
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name='URL标识')
    description = models.TextField(blank=True, verbose_name='分类描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '课程分类'
        verbose_name_plural = '课程分类'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Course(models.Model):
    """课程"""
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('published', '已发布'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='课程标题')
    slug = models.SlugField(max_length=200, unique=True, blank=True, verbose_name='URL标识')
    description = models.TextField(verbose_name='课程描述')
    cover_image = models.ImageField(upload_to='courses/covers/', blank=True, null=True, verbose_name='封面图片')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='分类')
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='courses', verbose_name='授课教师')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name='状态')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name='价格')
    is_free = models.BooleanField(default=True, verbose_name='免费课程')
    students = models.ManyToManyField(User, related_name='enrolled_courses', blank=True, verbose_name='学生')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '课程'
        verbose_name_plural = '课程'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('courses:detail', kwargs={'slug': self.slug})
    
    def get_total_lessons(self):
        """获取课程总课时数"""
        return sum(chapter.lessons.count() for chapter in self.chapters.all())
    
    def get_total_duration(self):
        """获取课程总时长（分钟）"""
        total = sum(lesson.duration for lesson in Lesson.objects.filter(chapter__course=self))
        return total


class Chapter(models.Model):
    """课程章节"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='chapters', verbose_name='课程')
    title = models.CharField(max_length=200, verbose_name='章节标题')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')
    description = models.TextField(blank=True, verbose_name='章节描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '章节'
        verbose_name_plural = '章节'
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Lesson(models.Model):
    """课时（视频课程）"""
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name='lessons', verbose_name='章节')
    title = models.CharField(max_length=200, verbose_name='课时标题')
    order = models.PositiveIntegerField(default=0, verbose_name='排序')
    description = models.TextField(blank=True, verbose_name='课时描述')
    video = models.FileField(upload_to='courses/videos/', blank=True, null=True, verbose_name='视频文件')
    video_url = models.URLField(blank=True, null=True, verbose_name='视频链接（外部）')
    duration = models.PositiveIntegerField(default=0, help_text='时长（分钟）', verbose_name='时长')
    is_free = models.BooleanField(default=True, verbose_name='免费观看')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '课时'
        verbose_name_plural = '课时'
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.chapter.course.title} - {self.title}"
    
    def get_absolute_url(self):
        return reverse('courses:lesson_detail', kwargs={
            'slug': self.chapter.course.slug,
            'lesson_id': self.id
        })

