from django.urls import path

from api.views import book_list, book_detail_list, book_update_view, book_delete_view
import api.views as v

urlpatterns =[
    path('',book_list,name='book_list'),
    path('detail/<int:pk>/',book_detail_list,name="book_detail_list"),
    path('update/<int:pk>/',book_update_view,name="book_update_list"),
    path('delete/<int:pk>/',book_delete_view,name="book_delete_view"),
    path('create/',v.book_post_view,name="book_post"),
]