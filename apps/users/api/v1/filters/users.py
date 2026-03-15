from datetime import date
import django_filters
from apps.users.models import Student, Judge, Teacher


class JudgeFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(
        field_name="full_name", lookup_expr="icontains"
    )
    age = django_filters.NumberFilter(method="filter_by_age")

    class Meta:
        model = Judge
        fields = ("full_name", "age")

    def filter_by_age(self, queryset, name, value):
        current_year = date.today().year
        birth_year = current_year - int(value)
        return queryset.filter(birthdate__year=birth_year)


class TeacherFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(
        field_name="full_name", lookup_expr="icontains"
    )
    age = django_filters.NumberFilter(method="filter_by_age")

    class Meta:
        model = Teacher
        fields = ("full_name", "age")

    def filter_by_age(self, queryset, name, value):
        current_year = date.today().year
        birth_year = current_year - int(value)
        return queryset.filter(birthdate__year=birth_year)


class StudentFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(
        field_name="full_name", lookup_expr="icontains"
    )
    age = django_filters.NumberFilter(method="filter_by_age")

    class Meta:
        model = Student
        fields = ("full_name", "age")

    def filter_by_age(self, queryset, name, value):
        current_year = date.today().year
        birth_year = current_year - int(value)
        return queryset.filter(birthdate__year=birth_year)
