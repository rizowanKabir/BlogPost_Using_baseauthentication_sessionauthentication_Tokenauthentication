from rest_framework import serializers
from .models import BlogPost

#create serializer here:

class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = "__all__"