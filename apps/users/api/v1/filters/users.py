import django_filters
from django.db.models import Q

from apps.users.models import Student


class StudentDetailFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(field_name='full_name', lookup_expr='icontains')
    student_id = django_filters.CharFilter(field_name='id')
    club = django_filters.CharFilter(field_name='club__id')
    status = django_filters.CharFilter(field_name='status')

    class Meta:
        model = Student
        fields = ('full_name', 'student_id', 'club', 'status')
