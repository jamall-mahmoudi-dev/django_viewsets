from blog.models import Post, Student
from rest_framework import serializers

class PostSerializer(serializers.ModelSerializer):  #ModelSerializer
    # email = serializers.EmailField()
    # name = serializers.CharField(max_length=255)
    class Meta:
        model = Post
        fields = '__all__'  #['id', 'name'] #
        
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'