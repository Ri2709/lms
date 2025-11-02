from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    # Authentication
    path('register/', views.UserRegistrationView.as_view(), name='user-register'),
    path('token/', TokenObtainPairView.as_view(), name='token-obtain-pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    # Authors
    path('authors/', views.AuthorListCreateView.as_view(), name='author-list-create'),
    
    # Genres
    path('genres/', views.GenreListCreateView.as_view(), name='genre-list-create'),
    
    # Books
    path('books/', views.BookListCreateView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    
    # Borrow Requests
    path('borrow/', views.BorrowRequestCreateView.as_view(), name='borrow-create'),
    path('borrow/list/', views.BorrowRequestListView.as_view(), name='borrow-list'),
    path('borrow/<int:pk>/approve/', views.approve_borrow_request, name='borrow-approve'),
    path('borrow/<int:pk>/reject/', views.reject_borrow_request, name='borrow-reject'),
    path('borrow/<int:pk>/return/', views.return_book, name='borrow-return'),
    
    # Book Reviews
    path('books/<int:book_id>/reviews/', views.BookReviewListCreateView.as_view(), name='book-review-list-create'),
    path('books/<int:book_id>/reviews/<int:pk>/', views.BookReviewDetailView.as_view(), name='book-review-detail'),
]