from rest_framework import serializers
from .models import *


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class VideoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Video
        fields = '__all__'


class CoursesSerializers(serializers.ModelSerializer):
    class Meta:
        model = Courses
        fields = '__all__'
        read_only_fields = ['author', 'status', 'students']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"   # или список: ["id", "title", "description", "price"]