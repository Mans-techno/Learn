from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', CategoryView.as_view()),
    path('videos/', VideoView.as_view()),
    path('courses/', CoursesView.as_view())
]
