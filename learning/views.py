from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import timedelta
from courses.models import Course, Lesson
from .models import LearningProgress, StudyRecord


@login_required
def dashboard_view(request):
    """学习仪表板"""
    user = request.user
    
    # 获取用户报名的课程
    enrolled_courses = user.enrolled_courses.all()
    
    # 获取学习进度统计
    total_progress = LearningProgress.objects.filter(user=user)
    completed_lessons = total_progress.filter(is_completed=True).count()
    total_lessons = total_progress.count()
    
    # 计算总学习时长（分钟）
    total_study_time = StudyRecord.objects.filter(user=user).aggregate(
        total=Sum('study_duration')
    )['total'] or 0
    
    # 获取最近7天的学习记录
    seven_days_ago = timezone.now().date() - timedelta(days=7)
    recent_records = StudyRecord.objects.filter(
        user=user,
        study_date__gte=seven_days_ago
    ).order_by('study_date')
    
    # 获取各课程的学习进度
    course_progress = []
    for course in enrolled_courses:
        course_lessons = []
        for chapter in course.chapters.all():
            for lesson in chapter.lessons.all():
                course_lessons.append(lesson)
        
        completed = LearningProgress.objects.filter(
            user=user,
            lesson__in=course_lessons,
            is_completed=True
        ).count()
        
        total = len(course_lessons)
        progress = int((completed / total * 100)) if total > 0 else 0
        
        course_progress.append({
            'course': course,
            'completed': completed,
            'total': total,
            'progress': progress,
        })
    
    context = {
        'enrolled_courses': enrolled_courses,
        'completed_lessons': completed_lessons,
        'total_lessons': total_lessons,
        'total_study_time': total_study_time,
        'recent_records': recent_records,
        'course_progress': course_progress,
    }
    return render(request, 'learning/dashboard.html', context)


@login_required
def course_progress_view(request, course_slug):
    """课程学习进度详情"""
    course = get_object_or_404(Course, slug=course_slug)
    
    # 检查用户是否已报名
    if not course.students.filter(id=request.user.id).exists():
        from django.contrib import messages
        from django.shortcuts import redirect
        messages.warning(request, '请先报名该课程')
        return redirect('courses:detail', slug=course_slug)
    
    # 获取所有章节和课时
    chapters = course.chapters.all().prefetch_related('lessons')
    
    # 获取每个课时的学习进度
    lesson_progress = {}
    for chapter in chapters:
        for lesson in chapter.lessons.all():
            progress = LearningProgress.objects.filter(
                user=request.user,
                lesson=lesson
            ).first()
            lesson_progress[lesson.id] = progress
    
    context = {
        'course': course,
        'chapters': chapters,
        'lesson_progress': lesson_progress,
    }
    return render(request, 'learning/course_progress.html', context)


@login_required
@require_http_methods(["POST"])
def save_progress_view(request):
    """保存学习进度（API）"""
    try:
        data = json.loads(request.body)
        lesson_id = data.get('lesson_id')
        watched_duration = data.get('watched_duration', 0)
        total_duration = data.get('total_duration', 0)
        
        lesson = get_object_or_404(Lesson, id=lesson_id)
        
        # 获取或创建学习进度
        progress, created = LearningProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={
                'watched_duration': watched_duration,
                'progress_percentage': 0,
            }
        )
        
        # 更新进度
        if total_duration > 0:
            progress_percentage = min(100, int((watched_duration / total_duration) * 100))
            progress.progress_percentage = progress_percentage
            progress.watched_duration = watched_duration
            progress.is_completed = progress_percentage >= 90
            progress.save()
        
        # 更新或创建学习记录
        today = timezone.now().date()
        study_record, created = StudyRecord.objects.get_or_create(
            user=request.user,
            course=lesson.chapter.course,
            study_date=today,
            defaults={'study_duration': 0, 'lessons_completed': 0}
        )
        
        # 更新学习时长（简单计算：每5秒保存一次，累计1分钟）
        if watched_duration > study_record.study_duration:
            study_record.study_duration = max(study_record.study_duration, watched_duration // 60)
            study_record.save()
        
        return JsonResponse({
            'success': True,
            'progress': progress.progress_percentage,
            'is_completed': progress.is_completed
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
