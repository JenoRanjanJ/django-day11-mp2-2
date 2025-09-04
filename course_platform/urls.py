from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from courses.views import home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('courses/', include('courses.urls')),
    path('accounts/', include('accounts.urls')),  # This includes our custom logout
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    # Remove the built-in logout path since we're using custom one
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)