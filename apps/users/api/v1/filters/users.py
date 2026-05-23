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

    CATEGORY_CHOICES = (
        ("kids", "Дети (0-7)"),
        ("juveniles", "Ювеналы (8-11)"),
        ("juniors", "Юниоры (12-15)"),
        ("youth", "Молодежь (16-18)"),
        ("adults", "Взрослые (19+)"),
    )

    type = django_filters.ChoiceFilter(
        method="filter_by_type", choices=CATEGORY_CHOICES
    )

    class Meta:
        model = Student
        fields = ("full_name", "age")

    def filter_by_age(self, queryset, name, value):
        current_year = date.today().year
        birth_year = current_year - int(value)
        return queryset.filter(birthdate__year=birth_year)

    def filter_by_type(self, queryset, name, value):
        today = date.today()

        types = {
            "kids": (0, 7),
            "juveniles": (8, 11),
            "juniors": (12, 15),
            "youth": (16, 18),
            "adults": (19, 80),
        }

        if value in types:
            min_age, max_age = types[value]

            start_date = today.replace(year=today.year - max_age - 1)
            end_date = today.replace(year=today.year - min_age)

            return queryset.filter(birthdate__gt=start_date, birthdate__lte=end_date)

        return queryset
