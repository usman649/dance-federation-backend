from drf_yasg.utils import swagger_auto_schema


def auto_schema(services_map: dict, **extra_kwargs):
    def decorator(func):
        status_code, services_cls = next(iter(services_map.items()))

        method = func.__name__.lower()
        request_serializer = getattr(
            services_cls,
            "request_serializer_class",
            getattr(services_cls, "serializer_class", None),
        )
        request_body = (
            request_serializer if method in ("post", "put", "patch") else None
        )

        response_serializer = getattr(services_cls, "response_serializer_class", None)
        status_code = getattr(services_cls, "status_code", status_code)

        responses = (
            {status_code: response_serializer}
            if response_serializer
            else {status_code: "No response body"}
        )

        base_kwargs = {}
        if request_body:
            base_kwargs["request_body"] = request_body
        base_kwargs["responses"] = responses
        base_kwargs.update(extra_kwargs)

        return swagger_auto_schema(**base_kwargs)(func)

    return decorator
