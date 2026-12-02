from django.urls import path
from .views import hello, status,about, ServiceRequestsListAPIView, service_request_summary


urlpatterns = [
    path("hello/", hello),
    path("status/",status),
    path("about/",about),
    path("requests/",ServiceRequestsListAPIView.as_view()),
    path("requests_summary/",service_request_summary),
]