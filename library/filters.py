import django_filters
from .models import Book


class BookFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    author = django_filters.CharFilter(field_name='author__name', lookup_expr='icontains')
    genre = django_filters.CharFilter(field_name='genres__name', lookup_expr='icontains')
    available = django_filters.BooleanFilter(method='filter_available')
    
    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'available']
    
    def filter_available(self, queryset, name, value):
        if value:
            return queryset.filter(available_copies__gt=0)
        return queryset.filter(available_copies=0)