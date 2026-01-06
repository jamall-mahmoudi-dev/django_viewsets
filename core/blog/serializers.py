from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    # email = serializers.EmailField()
    # name = serializers.CharField(max_length=255)
    class Meta:
        model = Student
        fields = '__all__'  #['id', 'name'] #
        