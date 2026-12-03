from django.urls import path
from . import views

urlpatterns = [
        path('my-applications/', views.my_applications, name='my_applications'),
    path('', views.job_list, name='job_list'),
    path('register/', views.register, name='register'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),
    path('post/', views.post_job, name='post_job'),
]