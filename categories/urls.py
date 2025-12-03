from django.urls import path
from . import views
urlpatterns = [
    path('',views.category_list, name ='category_list'),
    path('<int:pk>',views.category_details_update_delete, name ='category_details'),
]
