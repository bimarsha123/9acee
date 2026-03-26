from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from conference import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('registration/', views.registration, name='registration'),
    path('abstract-submission/', views.abstract_submission, name='abstract_submission'),
    path('schedule/', views.schedule, name='schedule'),
    path('downloads/', views.downloads, name='downloads'),
    path('photos/', views.photos, name='photos'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
