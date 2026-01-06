
from django.db.models import QuerySet
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.generics import GenericAPIView, ListAPIView
from rest_framework import mixins
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework import viewsets
from rest_framework.response import Response
from .serializers import PostSerializer, StudentSerializer
from django.shortcuts import get_object_or_404
from ...models import Post, Student
from rest_framework import status


@api_view(['GET', 'POST', 'PUT'])  # , 'PUT'
def post_list(request):
    return Response({'message': 'OK...'})



class PostList(APIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer
    def get(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = PostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
        
        
        
        
        
        
'''class PostList(ListAPIView):  #GenericAPIView, mixins.ListModelMixin, mixins.CreateModelMixin
    """  metos post and get in class base view in doango"""
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer
    queryset = Post.objects.all()'''
    
    
'''class PostDetail(GenericAPIView, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer
    queryset = Post.objects.all()
    # lookup_field = 'pk'
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs) 
    
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)'''
  
  
  
  
    
 # Examle Mahmoudi   
'''class PostViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer
    queryset = Post.objects.all()
    def list(self, request):
        serializers = self.serializer_class(self.queryset, many=True)
        return Response(serializers.data)
    
    def retrieve(self, request, pk=None):
        post_object = get_object_or_404(self.queryset, pk=pk)
        serializer = self.serializer_class(post_object)
        return Response(serializer.data)
    def create(self, request):
        pass'''
    

class PostViewSet(viewsets.ModelViewSet):  # neeed route path 
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    
class StudentModelViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
               
# data = {"id": 20 , "name":"Django"} 

# @api_view(['GET', 'DELETE'])
# def post_detail(request, id):
#     try:
#         # posts = Post.objects.get(pk=id)
#         posts = get_object_or_404(Post, pk=id)
#         serializer = PostSerializer(posts)
#         print(serializer.data)
#         return Response(serializer.data)
#     except Post.DoesNotExist: 
#         return Response({"details :Post dose not exist : "}, status=status.HTTP_404_NOT_FOUND)
        

# class PostDetail(APIView):
#     """creating calss postdetail for test """
#     permission_classes = [IsAuthenticatedOrReadOnly]   
#     serializer_class = PostSerializer
    
#     def get(self, request, id):
#         # posts = Post.objects.get(pk=id)
#         posts = get_object_or_404(Post, pk=id)
#         serializer = self.serializer_class(posts)
#         return Response(serializer.data)
         
#     def put(self, request, id):
#         # posts = Post.objects.get(pk=id)
#         posts = get_object_or_404(Post, pk=id)
#         serializer = self.serializer_class(posts, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
        