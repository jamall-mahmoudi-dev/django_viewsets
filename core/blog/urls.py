from django.urls import path, include
from .views import  home, test00, test
from .views import student_list, StudentListAPI , StudentDetailAPI

app_name = 'blog'

urlpatterns = [
    path('api/v1/', include('blog.api.v1.urls')),
    path('blog/home/<int:pid>/', home),
    path("blog/", student_list),
    path('', home, name='home'),
    path('test/', test, name='test'),   
    path('test00/', test00, name='test00'),
    # path('post_list/', post_list, name='post_list'),
    path("api/students/", StudentListAPI.as_view()),
    path("api/students/<int:pk>/", StudentDetailAPI.as_view()),
]