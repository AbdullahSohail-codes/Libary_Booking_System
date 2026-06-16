from django.urls import path
from . import views

urlpatterns = [
    path('', views.BookListView.as_view(), name='book-list'),
    path('<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    path('create/', views.BookCreateView.as_view(), name='book-create'),
    path('<int:pk>/delete/', views.BookDeleteView.as_view(), name='book-delete'),
    path('by-author/', views.books_by_author, name='books-by-author'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
]