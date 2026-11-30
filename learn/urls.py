from django.urls import path
from .views import *

urlpatterns = [
    path('category/', CategoryListCreateView.as_view(), name='category'),
    path('video/', VideoListCreateView.as_view(), name='video'),
    path('courses/', CoursesListCreateView.as_view(), name='courses'),
    path("course/", CourseListView.as_view(), name='course'),
]
