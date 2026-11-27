from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from accounts.permissions import IsTeacherOrReadOnly, IsStudent, IsSuperUser
from .models import *
from .serializers import *
# Create your views here.


class CategoryListCreateView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [IsTeacherOrReadOnly]


class VideoListCreateView(ListCreateAPIView):
    queryset = Video.objects.all()
    serializer_class = VideoSerializers
    permission_classes = [IsTeacherOrReadOnly]


class CoursesListCreateView(ListCreateAPIView):
    queryset = Courses.objects.filter(status='approved')
    serializer_class = CoursesSerializers
    permission_classes = [IsTeacherOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
