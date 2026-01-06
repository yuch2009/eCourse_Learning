from django.contrib import admin
from .models import Category, Course, Chapter, Lesson


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1
    fields = ('title', 'order', 'duration', 'is_free')


class ChapterInline(admin.TabularInline):
    model = Chapter
    extra = 1
    fields = ('title', 'order')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'category', 'status', 'is_free', 'created_at')
    list_filter = ('status', 'is_free', 'category', 'created_at')
    search_fields = ('title', 'description', 'instructor__username')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ChapterInline]
    filter_horizontal = ('students',)
    
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'slug', 'description', 'cover_image', 'category')
        }),
        ('教师与状态', {
            'fields': ('instructor', 'status', 'is_free', 'price')
        }),
        ('学生', {
            'fields': ('students',)
        }),
    )


@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order', 'created_at')
    list_filter = ('course', 'created_at')
    search_fields = ('title', 'course__title')
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'chapter', 'order', 'duration', 'is_free', 'created_at')
    list_filter = ('is_free', 'created_at')
    search_fields = ('title', 'chapter__course__title')
    raw_id_fields = ('chapter',)

