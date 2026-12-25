from rest_framework import serializers
from .models import Task

# serializers → DRF nu module chhe.
# Task → aapdu Django model.
# TaskSerializer → aapde banavelo serializer class.
# ModelSerializer → model na fields na aadhare serializer banavvama help kare chhe.
# model = Task → kaya model sathe serializer kaam karse e batave chhe.
# fields = "__all__" → model na badha fields serializer ma include karse.

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"