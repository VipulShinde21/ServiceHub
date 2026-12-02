from django.shortcuts import render
from django.http import JsonResponse
from .models import ServiceRequest
from django.db.models import Count,Q

# Create your views here.

def hello(request):
    return JsonResponse(
        {
            "message": "ServiceHub API is Running..."
        }
    )

def status(request):
    return JsonResponse({
        "status": "running"
    })

def about(request):
    return JsonResponse({
        "project": "ServiceHub",
        "version": "1.0"
    })


from rest_framework.views import APIView
from rest_framework.response import Response
from tickets.serializers import ServiceRequestSerializer
from .pagination import ServiceRequestPagination

class ServiceRequestsListAPIView(APIView):

    def get(self, request):

        status = request.query_params.get("status")
        if status:
            queryset = ServiceRequest.objects.filter(status=status)
        else:
            queryset = ServiceRequest.objects.all()

        paginator = ServiceRequestPagination()
        page = paginator.paginate_queryset(queryset, request)

        serializer = ServiceRequestSerializer(page, many=True)

        # return Response(serializer.data)
        return paginator.get_paginated_response(serializer.data)



# def service_requests(request):

#     Status = request.GET.get("status")
#     print("STATUS:", repr(Status))
#     print("DATABASE COUNT:", ServiceRequest.objects.count())

#     if Status:
#         queryset = ServiceRequest.objects.filter(status=Status)
#     else:
#         queryset = ServiceRequest.objects.all()


#     data = list(queryset.values())
#     print("RECORD COUNT:", len(data))
#     return JsonResponse(
#         data, safe = False
#     )


def service_request_summary(request):
    summary = ServiceRequest.objects.aggregate(

        total_requests = Count("id"),

        open_requests = Count(
            "id",
            filter=Q(status="OPEN")
        ),

        inprogress_requests = Count(
            "id",
            filter=Q(status="IN_PROGRESS")
        ),  

        resolved_requests = Count(
            "id",
            filter=Q(status="RESOLVED")
        ),

        closed_requests = Count(
            "id",
            filter=Q(status="CLOSED")
        )
    )

    return JsonResponse(summary)