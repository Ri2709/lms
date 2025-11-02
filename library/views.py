from rest_framework import generics, status, filters, serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from django.db import transaction
from django.contrib.auth import get_user_model

from .models import Author, Genre, Book, BorrowRequest, BookReview
from .serializers import (
    UserRegistrationSerializer, AuthorSerializer, GenreSerializer,
    BookListSerializer, BookDetailSerializer, BookCreateUpdateSerializer,
    BorrowRequestSerializer, BookReviewSerializer
)
from .permissions import IsLibrarian, IsStudent, IsOwnerOrReadOnly, IsLibrarianOrReadOnly
from .filters import BookFilter

User = get_user_model()


# Authentication Views
class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]


# Author Views
class AuthorListCreateView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsLibrarianOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']


# Genre Views
class GenreListCreateView(generics.ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [IsLibrarianOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']


# Book Views
class BookListCreateView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    permission_classes = [IsLibrarianOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = BookFilter
    search_fields = ['title', 'author__name', 'isbn']
    ordering_fields = ['title', 'created_at', 'available_copies']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BookCreateUpdateSerializer
        return BookListSerializer


class BookDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    permission_classes = [IsLibrarianOrReadOnly]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BookCreateUpdateSerializer
        return BookDetailSerializer


# Borrow Request Views
class BorrowRequestCreateView(generics.CreateAPIView):
    serializer_class = BorrowRequestSerializer
    permission_classes = [IsStudent]

    def perform_create(self, serializer):
        # The book validation and assignment is handled in the serializer
        serializer.save()


class BorrowRequestListView(generics.ListAPIView):
    serializer_class = BorrowRequestSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'book']
    ordering_fields = ['requested_at', 'approved_at']

    def get_queryset(self):
        if self.request.user.role == 'LIBRARIAN':
            return BorrowRequest.objects.all()
        return BorrowRequest.objects.filter(user=self.request.user)


@api_view(['PATCH'])
@permission_classes([IsLibrarian])
def approve_borrow_request(request, pk):
    try:
        borrow_request = BorrowRequest.objects.get(pk=pk)
        
        if borrow_request.status != 'PENDING':
            return Response(
                {'error': 'Only pending requests can be approved'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        book = borrow_request.book
        if book.available_copies <= 0:
            return Response(
                {'error': 'Book is not available'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        with transaction.atomic():
            borrow_request.status = 'APPROVED'
            borrow_request.approved_at = timezone.now()
            borrow_request.save()
            
            book.available_copies -= 1
            book.save()
        
        serializer = BorrowRequestSerializer(borrow_request)
        return Response(serializer.data)
        
    except BorrowRequest.DoesNotExist:
        return Response(
            {'error': 'Borrow request not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['PATCH'])
@permission_classes([IsLibrarian])
def reject_borrow_request(request, pk):
    try:
        borrow_request = BorrowRequest.objects.get(pk=pk)
        
        if borrow_request.status != 'PENDING':
            return Response(
                {'error': 'Only pending requests can be rejected'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        borrow_request.status = 'REJECTED'
        borrow_request.save()
        
        serializer = BorrowRequestSerializer(borrow_request)
        return Response(serializer.data)
        
    except BorrowRequest.DoesNotExist:
        return Response(
            {'error': 'Borrow request not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['PATCH'])
@permission_classes([IsLibrarian])
def return_book(request, pk):
    try:
        borrow_request = BorrowRequest.objects.get(pk=pk)
        
        if borrow_request.status != 'APPROVED':
            return Response(
                {'error': 'Only approved requests can be returned'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        with transaction.atomic():
            borrow_request.status = 'RETURNED'
            borrow_request.returned_at = timezone.now()
            borrow_request.save()
            
            book = borrow_request.book
            book.available_copies += 1
            book.save()
        
        serializer = BorrowRequestSerializer(borrow_request)
        return Response(serializer.data)
        
    except BorrowRequest.DoesNotExist:
        return Response(
            {'error': 'Borrow request not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )


# Book Review Views
class BookReviewListCreateView(generics.ListCreateAPIView):
    serializer_class = BookReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        book_id = self.kwargs['book_id']
        return BookReview.objects.filter(book_id=book_id)

    def perform_create(self, serializer):
        book_id = self.kwargs['book_id']
        try:
            book = Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            raise serializers.ValidationError("Book does not exist")
        
        # Check if user already reviewed this book
        if BookReview.objects.filter(user=self.request.user, book=book).exists():
            raise serializers.ValidationError("You have already reviewed this book")
        
        serializer.save(user=self.request.user, book=book)


class BookReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookReviewSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_queryset(self):
        book_id = self.kwargs['book_id']
        return BookReview.objects.filter(book_id=book_id)