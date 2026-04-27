from django.urls import path
from.views import create_Book, show_Book, info_Book, update_Book ,delete_Book, home

urlpatterns =[
    path('create-Book/',create_Book,name='create_Book_url'),
    path('show-Book/',show_Book,name='show_Book_url'),
    path('info-Book/<int:pk>/',info_Book,name='info_Book_url'),
    path('update-Book/<int:pk>/',update_Book,name='update_Book_url'),
    path('delete-Book/<int:pk>/',delete_Book,name='delete_Book_url'),
    path('home/',home, name='home_url')


]

