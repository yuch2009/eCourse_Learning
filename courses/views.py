from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Course, Chapter, Lesson, Category
from .forms import CourseForm, ChapterForm, LessonForm
from accounts.models import User


def course_list_view(request):
    """课程列表页"""
    courses = Course.objects.filter(status='published')
    
    # 搜索功能
    search_query = request.GET.get('search', '')
    if search_query:
        courses = courses.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # 分类筛选
    category_slug = request.GET.get('category', '')
    if category_slug:
        courses = courses.filter(category__slug=category_slug)
    
    # 排序
    sort_by = request.GET.get('sort', '-created_at')
    courses = courses.order_by(sort_by)
    
    # 分页
    paginator = Paginator(courses, 12)
    page = request.GET.get('page')
    courses = paginator.get_page(page)
    
    categories = Category.objects.all()
    
    context = {
        'courses': courses,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_slug,
    }
    return render(request, 'courses/list.html', context)


def course_detail_view(request, slug):
    """课程详情页"""
    course = get_object_or_404(Course, slug=slug, status='published')
    chapters = course.chapters.all().prefetch_related('lessons')
    
    # 检查用户是否已报名
    is_enrolled = False
    if request.user.is_authenticated:
        is_enrolled = course.students.filter(id=request.user.id).exists()
    
    context = {
        'course': course,
        'chapters': chapters,
        'is_enrolled': is_enrolled,
    }
    return render(request, 'courses/detail.html', context)


@login_required
def lesson_detail_view(request, slug, lesson_id):
    """课时详情页（视频播放）"""
    course = get_object_or_404(Course, slug=slug, status='published')
    lesson = get_object_or_404(Lesson, id=lesson_id, chapter__course=course)
    
    # 检查用户是否已报名
    is_enrolled = course.students.filter(id=request.user.id).exists()
    if not is_enrolled and not course.is_free:
        messages.warning(request, '请先报名该课程')
        return redirect('courses:detail', slug=slug)
    
    # 获取所有章节和课时（用于导航）
    chapters = course.chapters.all().prefetch_related('lessons')
    
    # 获取上一个和下一个课时
    all_lessons = Lesson.objects.filter(chapter__course=course).order_by('chapter__order', 'order')
    lesson_list = list(all_lessons)
    current_index = lesson_list.index(lesson) if lesson in lesson_list else -1
    
    prev_lesson = lesson_list[current_index - 1] if current_index > 0 else None
    next_lesson = lesson_list[current_index + 1] if current_index < len(lesson_list) - 1 else None
    
    context = {
        'course': course,
        'lesson': lesson,
        'chapters': chapters,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
    }
    return render(request, 'courses/lesson_detail.html', context)


@login_required
def enroll_course_view(request, slug):
    """报名课程"""
    course = get_object_or_404(Course, slug=slug, status='published')
    
    if course.students.filter(id=request.user.id).exists():
        messages.info(request, '您已经报名该课程')
    else:
        course.students.add(request.user)
        messages.success(request, f'成功报名课程：{course.title}')
    
    return redirect('courses:detail', slug=slug)


@login_required
def course_create_view(request):
    """创建课程（教师）"""
    if not request.user.is_teacher() and not request.user.is_admin_user():
        messages.error(request, '只有教师可以创建课程')
        return redirect('courses:list')
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, '课程创建成功！')
            return redirect('courses:detail', slug=course.slug)
    else:
        form = CourseForm()
    
    return render(request, 'courses/form.html', {
        'form': form,
        'title': '创建课程'
    })


@login_required
def course_edit_view(request, slug):
    """编辑课程（教师）"""
    course = get_object_or_404(Course, slug=slug)
    
    # 权限检查
    if course.instructor != request.user and not request.user.is_admin_user():
        messages.error(request, '您没有权限编辑此课程')
        return redirect('courses:detail', slug=slug)
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, '课程更新成功！')
            return redirect('courses:detail', slug=course.slug)
    else:
        form = CourseForm(instance=course)
    
    return render(request, 'courses/form.html', {
        'form': form,
        'course': course,
        'title': '编辑课程'
    })


@login_required
def chapter_create_view(request, slug):
    """创建章节"""
    course = get_object_or_404(Course, slug=slug)
    
    if course.instructor != request.user and not request.user.is_admin_user():
        messages.error(request, '您没有权限')
        return redirect('courses:detail', slug=slug)
    
    if request.method == 'POST':
        form = ChapterForm(request.POST)
        if form.is_valid():
            chapter = form.save(commit=False)
            chapter.course = course
            chapter.save()
            messages.success(request, '章节创建成功！')
            return redirect('courses:detail', slug=slug)
    else:
        form = ChapterForm()
    
    return render(request, 'courses/chapter_form.html', {
        'form': form,
        'course': course,
        'title': '创建章节'
    })


@login_required
def lesson_create_view(request, slug, chapter_id):
    """创建课时"""
    course = get_object_or_404(Course, slug=slug)
    chapter = get_object_or_404(Chapter, id=chapter_id, course=course)
    
    if course.instructor != request.user and not request.user.is_admin_user():
        messages.error(request, '您没有权限')
        return redirect('courses:detail', slug=slug)
    
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.chapter = chapter
            lesson.save()
            messages.success(request, '课时创建成功！')
            return redirect('courses:detail', slug=slug)
    else:
        form = LessonForm()
    
    return render(request, 'courses/lesson_form.html', {
        'form': form,
        'course': course,
        'chapter': chapter,
        'title': '创建课时'
    })

