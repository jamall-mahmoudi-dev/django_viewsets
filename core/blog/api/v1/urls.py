from django.db.models.base import router
from django.urls import path
from . import views
from rest_framework.routers  import DefaultRouter 

router = DefaultRouter()
router.register(r'post', views.PostViewSet, basename='post')
# router.register(r'student', views.StudentModelViewSet, basename='student')
# app_name = 'api_v1'


urlpatterns = [
    path('post/', views.post_list, name='post_list'),
    # path('post/', views.PostList.as_view(), name='PostList'),
    # path('post/', views.PostDetail.as_view(), name='PostDetail'),
    # path('post/', views.PostViewSet.as_view({'get': 'list', 'post':'create'}), name='Post-ViewSet'),
    # path('post/<int:pk>', views.PostViewSet.as_view({'get': 'retrieve', }), name='Post-ViewSet'),
    # path('post/<int:id>/', views.post_detail, name='post_detail'),
    # path('post/<int:pk>/', views.PostDetail.as_view(), name='PostDetail'),
]
urlpatterns += router.urls 