from django.core.paginator import Paginator


def get_paginated_response(data, **kwargs):
    page = kwargs.pop("page", 1)
    size = kwargs.pop("size", 10)

    paginator = Paginator(data, size)
    page_obj = paginator.get_page(page)

    return {
        "count": paginator.count,
        "total_pages": paginator.num_pages,
        "previous": page_obj.has_previous(),
        "next": page_obj.has_next(),
        "result": list(page_obj),
    }
