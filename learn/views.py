from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from accounts.permissions import IsTeacherOrReadOnly, IsStudent, IsSuperUser
from .models import *
from .serializers import *
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import CoursesFilter
from .paginations import CustomPagination
# Create your views here.


class CategoryListCreateView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [IsTeacherOrReadOnly]
    pagination_class = CustomPagination


class VideoListCreateView(ListCreateAPIView):
    queryset = Video.objects.all()
    serializer_class = VideoSerializers
    permission_classes = [IsTeacherOrReadOnly]
    pagination_class = CustomPagination


class CoursesListCreateView(ListCreateAPIView):
    queryset = Courses.objects.filter(status='approved')
    serializer_class = CoursesSerializers
    permission_classes = [IsTeacherOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = CoursesFilter
    search_fields = ['title', 'description']
    pagination_class = CustomPagination

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.generics import ListAPIView


@method_decorator(cache_page(60), name='dispatch')
class CourseListView(ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
