from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    #path("admin/", admin.site.urls),
    path('blog/', views.BlogPost_ListCreate.as_view(), name='BlogPost_ListCreate'),
    path('blog/<int:pk>/', views.BlogPost_Update_Delete.as_view(), name='BlogPost_update_Delete'),
]