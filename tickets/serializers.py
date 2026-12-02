from rest_framework import serializers
from .models import ServiceRequest


class ServiceRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceRequest
        fields = "__all__"

# A serializer is a component that converts complex Python objects, such as Django model instances, into data formats that can be rendered into JSON.