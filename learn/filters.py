import django_filters
from .models import Courses


class CoursesFilter(django_filters.FilterSet):
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte')

    class Meta:
        model = Courses
        fields = ['category', 'author', 'price_min', 'price_max']
