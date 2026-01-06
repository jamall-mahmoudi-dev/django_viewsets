from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from blog.models import Post, Student 
from .serializers import StudentSerializer
from django.core.paginator import Paginator



def home(request):
    # posts = get_object_or_404(Post, id=pid, status=1)
    # posts = Post.objects.filter(status=True)
    posts = Post.objects.all()
    # posts = get_object_or_404(Post, id=pid)
    context = {'posts': posts}
    return render(request, 'blog/home.html', context)

def test(request):      
    posts = Post.objects.all()
    context = {'posts': posts}

    if request.method == 'POST':
        print(request.POST.get('name'))

    return render(request, 'blog/test.html', context)









def test00(request):
    posts = Post.objects.all()
    context = {'posts': posts}
    return render(request, 'blog/test.html', context)

def student_list(request):
    students = Student.objects.all()
    return render(request, "blog/students.html", {
        "students": students
    })




# test paginator

def post_list(request):
    posts = Post.objects.all()
    paginator = Paginator(posts, 3)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/post_list.html', {
        'page_obj': page_obj
    })
class StudentListAPI(APIView):
    # Function GET /api/students/
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    #  Function POST /api/students/
    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailAPI(APIView):
    # Function DELETE /api/students/<pk>/
    def delete(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
