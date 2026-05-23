from django.core.paginator import Paginator
from rest_framework.response import Response


class BaseResponse:
    def get_paginated_response(self, data, request, **kwargs):
        param = request.query_params.dict()
        page = param.get("page", 1)
        size = param.get("size", 10)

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
        return Response(data)
