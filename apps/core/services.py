from django.core.paginator import Paginator
from rest_framework.response import Response


class BaseResponse:
    def get_paginated_response(self, data, **kwargs):
        page = kwargs.pop("page", 1)
        size = kwargs.pop("size", 10)

        paginator = Paginator(data, size)
        page_obj = paginator.get_page(page)
        result = {
            "count": paginator.count,
            "previous": page_obj.has_previous(),
            "next": page_obj.has_next(),
            "result": list(page_obj),
        }

        return Response(result)

    def get_response(self, data, **kwargs):
        result = {
            "result": data,
        }
        return Response(result)
