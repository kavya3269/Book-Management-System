from django.urls import path
from .views import *

urlpatterns=[
    path("",dashboard,name="dashboard"),
    path("books/", admin_books,name="admin_books"),
    path("add-book/", add_book,name="add_book"),
    path("delete-book/<int:id>/",delete_book, name="delete_book"),
    path("update-book/<int:id>/", update_book, name="update_book"),
    path("logout/", logout_page, name="logout"),

]