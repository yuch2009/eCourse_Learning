from django import forms
from .models import Course, Chapter, Lesson, Category


class CourseForm(forms.ModelForm):
    """课程表单"""
    class Meta:
        model = Course
        fields = ('title', 'description', 'cover_image', 'category', 'status', 'is_free', 'price')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'cover_image': forms.FileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'is_free': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class ChapterForm(forms.ModelForm):
    """章节表单"""
    class Meta:
        model = Chapter
        fields = ('title', 'order', 'description')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class LessonForm(forms.ModelForm):
    """课时表单"""
    class Meta:
        model = Lesson
        fields = ('title', 'order', 'description', 'video', 'video_url', 'duration', 'is_free')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'video': forms.FileInput(attrs={'class': 'form-control', 'accept': 'video/*'}),
            'video_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'is_free': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

