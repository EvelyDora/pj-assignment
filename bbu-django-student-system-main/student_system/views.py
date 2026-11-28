from django.shortcuts import render
from django.db.models import Count
from students.models import Student
from courses.models import Course
from enrollments.models import Enrollment

def home(request):
    """Home page with system statistics and 3-role demo test accounts"""
    test_accounts = [
        {
            'role_title': 'អ្នកគ្រប់គ្រងប្រព័ន្ធ (Admin / Superuser)',
            'role_key': 'admin',
            'username': 'admin',
            'password': 'admin123456',
            'badge': 'Superuser & Staff',
            'badge_class': 'bg-dark text-white',
            'border_class': 'border-dark',
            'icon': '👑',
            'description': 'សិទ្ធិខ្ពស់បំផុតក្នុងប្រព័ន្ធ អាចចូលផ្ទាំងគ្រប់គ្រង Django Admin Panel និងគ្រប់គ្រងទិន្នន័យទាំងអស់។',
            'scope': [
                'ចូលប្រើ Django Admin Panel (/admin/)',
                'បង្កើត កែប្រែ និងលុបនិស្សិតទាំងអស់',
                'គ្រប់គ្រងវគ្គសិក្សា និងការចុះឈ្មោះពេញលេញ',
            ],
            'login_url': '/admin/',
            'button_text': 'ចូលគ្រប់គ្រង (Admin)',
            'btn_class': 'btn-dark',
        },
        {
            'role_title': 'សាស្ត្រាចារ្យ (Faculty / Teacher)',
            'role_key': 'teacher',
            'username': 'teacher',
            'password': 'teacher123456',
            'badge': 'Faculty / Staff',
            'badge_class': 'bg-primary text-white',
            'border_class': 'border-primary',
            'icon': '👨‍🏫',
            'description': 'សិទ្ធិជាគ្រូបង្រៀន/បុគ្គលិក អាចមើលបញ្ជីសិស្សទាំងអស់ គ្រប់គ្រងវគ្គសិក្សា និងដាក់ពិន្ទុ Grade។',
            'scope': [
                'មើលបញ្ជីឈ្មោះនិស្សិតទូទាំងសាកលវិទ្យាល័យ',
                'គ្រប់គ្រងវគ្គសិក្សា និងកែប្រែការចុះឈ្មោះ',
                'ដាក់ពិន្ទុ (Add Grades) និងលុប/កែប្រែទិន្នន័យ',
            ],
            'login_url': '/login/',
            'button_text': 'ចូលជាគ្រូ (Teacher)',
            'btn_class': 'btn-primary',
        },
        {
            'role_title': 'និស្សិត (Regular Student)',
            'role_key': 'student',
            'username': 'student',
            'password': 'student123456',
            'badge': 'Student: STU-BBU-001',
            'badge_class': 'bg-success text-white',
            'border_class': 'border-success',
            'icon': '🎓',
            'description': 'សិទ្ធិជានិស្សិតធម្មតា មើលនិងកែប្រែបានតែប្រវត្តិរូបផ្ទាល់ខ្លួន មិនអាចមើល កែប្រែ ឬលុបអ្នកដទៃឡើយ។',
            'scope': [
                'មើល និងកែប្រែបានតែប្រវត្តិរូបផ្ទាល់ខ្លួន',
                'មើល Transcript និងលទ្ធផលសិក្សាផ្ទាល់ខ្លួន',
                '🔒 ត្រូវបានរារាំង មិនឱ្យមើល កែប្រែ ឬលុបអ្នកដទៃ (403)',
            ],
            'login_url': '/login/',
            'button_text': 'ចូលជានិស្សិត (Student)',
            'btn_class': 'btn-success',
        },
    ]

    recent_enrollments = Enrollment.objects.select_related('student', 'course').order_by('-created_at')[:4]

    courses_qs = Course.objects.annotate(enrolled_count=Count('enrollments')).order_by('-enrolled_count', 'code')[:4]
    max_enrolled = max((c.enrolled_count for c in courses_qs), default=1) or 1
    course_stats = []
    for c in courses_qs:
        pct = int((c.enrolled_count / max_enrolled) * 100) if c.enrolled_count > 0 else 8
        course_stats.append({
            'id': c.pk,
            'code': c.code,
            'title': c.title,
            'enrolled_count': c.enrolled_count,
            'percent': pct,
        })

    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()
    active_students = Student.objects.filter(is_active=True).count()
    active_courses = Course.objects.filter(status='ACTIVE').count()

    active_percent = round((active_students / total_students) * 100) if total_students > 0 else 0
    avg_enroll_per_course = round(total_enrollments / total_courses, 1) if total_courses > 0 else 0
    avg_courses_per_student = round(total_enrollments / total_students, 1) if total_students > 0 else 0

    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'active_students': active_students,
        'active_courses': active_courses,
        'active_percent': active_percent,
        'avg_enroll_per_course': avg_enroll_per_course,
        'avg_courses_per_student': avg_courses_per_student,
        'recent_enrollments': recent_enrollments,
        'course_stats': course_stats,
        'test_accounts': test_accounts,
    }
    return render(request, 'home.html', context)

