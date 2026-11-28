"""
URL configuration for student_system project.
"""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.templatetags.static import static as static_url
from django.http import JsonResponse
from . import views

urlpatterns = [
    # Favicon
    path('favicon.ico', RedirectView.as_view(url=static_url('images/favicon.ico'), permanent=True)),
    path('.well-known/appspecific/com.chrome.devtools.json', lambda request: JsonResponse({}, status=200)),

    path('', views.home, name='home'),
    path('admin/', admin.site.urls),

    # Authentication
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/', include('django.contrib.auth.urls')),

    # App URLs
    path('students/', include('students.urls')),
    path('courses/', include('courses.urls')),
    path('enrollments/', include('enrollments.urls')),
]

# Optional REST Framework
try:
    import rest_framework  # noqa
    urlpatterns += [
        path('api-auth/', include('rest_framework.urls')),
        path('api/', include('student_system.api_urls')),
    ]
except ImportError:
    pass

# Media & Static files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=str(settings.BASE_DIR / 'static'))
