from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Author, Genre, Book, BorrowRequest, BookReview

User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'role', 'password', 'password_confirm')

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Passwords don't match")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role')
        read_only_fields = ('id',)


class AuthorSerializer(serializers.ModelSerializer):
    books_count = serializers.SerializerMethodField()

    class Meta:
        model = Author
        fields = ('id', 'name', 'bio', 'books_count', 'created_at')
        read_only_fields = ('id', 'created_at')

    def get_books_count(self, obj):
        return obj.books.count()


class GenreSerializer(serializers.ModelSerializer):
    books_count = serializers.SerializerMethodField()

    class Meta:
        model = Genre
        fields = ('id', 'name', 'books_count', 'created_at')
        read_only_fields = ('id', 'created_at')

    def get_books_count(self, obj):
        return obj.books.count()


class BookListSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.name', read_only=True)
    genres_names = serializers.StringRelatedField(source='genres', many=True, read_only=True)

    class Meta:
        model = Book
        fields = ('id', 'title', 'author_name', 'genres_names', 'isbn', 
                 'available_copies', 'total_copies', 'created_at')


class BookDetailSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    genres = GenreSerializer(many=True, read_only=True)
    reviews_count = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = ('id', 'title', 'author', 'genres', 'isbn', 'available_copies', 
                 'total_copies', 'reviews_count', 'average_rating', 'created_at', 'updated_at')

    def get_reviews_count(self, obj):
        return obj.reviews.count()

    def get_average_rating(self, obj):
        reviews = obj.reviews.all()
        if reviews:
            return round(sum(review.rating for review in reviews) / len(reviews), 2)
        return None


class BookCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ('title', 'author', 'genres', 'isbn', 'available_copies', 'total_copies')

    def validate(self, attrs):
        if attrs.get('available_copies', 0) > attrs.get('total_copies', 0):
            raise serializers.ValidationError("Available copies cannot exceed total copies")
        return attrs


class BorrowRequestSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    book = BookListSerializer(read_only=True)
    book_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = BorrowRequest
        fields = ('id', 'book', 'book_id', 'user', 'status', 'requested_at', 
                 'approved_at', 'returned_at')
        read_only_fields = ('id', 'user', 'status', 'requested_at', 'approved_at', 'returned_at')

    def validate_book_id(self, value):
        try:
            book = Book.objects.get(id=value)
            if book.available_copies <= 0:
                raise serializers.ValidationError("Book is not available for borrowing")
            return value
        except Book.DoesNotExist:
            raise serializers.ValidationError("Book does not exist")

    def create(self, validated_data):
        book_id = validated_data.pop('book_id')
        book = Book.objects.get(id=book_id)
        user = self.context['request'].user
        
        # Check if user already has a pending/approved request for this book
        existing_request = BorrowRequest.objects.filter(
            user=user,
            book=book,
            status__in=['PENDING', 'APPROVED']
        ).exists()
        
        if existing_request:
            raise serializers.ValidationError("You already have a pending or approved request for this book")
        
        validated_data['book'] = book
        validated_data['user'] = user
        return super().create(validated_data)


class BookReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = BookReview
        fields = ('id', 'user', 'rating', 'comment', 'created_at')
        read_only_fields = ('id', 'user', 'created_at')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        validated_data['book'] = self.context['book']
        return super().create(validated_data)