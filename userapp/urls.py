from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("books/", view_books, name="books"),
    path("book/<int:id>/", book_detail, name="book_detail"),
    path("login/", login_page, name="login"),
    path("register/", register_page, name="register"),
    path("logout/", logout_user, name="logout"),
]
