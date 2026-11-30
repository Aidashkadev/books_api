from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:  # неожиданная ошибка сервера
        return Response({"status_code": 500, "error": "Internal Server Error"}, status=500)
    response.data = {"status_code": response.status_code, "error": response.data}
    return response