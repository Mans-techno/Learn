from django.db import models
from accounts.models import CustomUser
# Create your models here.


class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Video(models.Model):
    video = models.FileField()

    def __str__(self):
        return self.video.name


class Courses(models.Model):
    title = models.CharField(max_length=70)
    description = models.TextField()
    price = models.IntegerField()
    about_courses = models.TextField()
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='author')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category')
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='courses')
    status = models.CharField(max_length=20, default='pending')
    students = models.ManyToManyField(CustomUser, related_name='bought_courses', blank=True)

    def __str__(self):
        return self.title

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

