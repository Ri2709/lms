from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Author, Genre, Book, BorrowRequest, BookReview


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'books_count', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('created_at',)
    
    def books_count(self, obj):
        return obj.books.count()
    books_count.short_description = 'Books Count'


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'books_count', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('created_at',)
    
    def books_count(self, obj):
        return obj.books.count()
    books_count.short_description = 'Books Count'


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'available_copies', 'total_copies', 'created_at')
    list_filter = ('author', 'genres', 'created_at')
    search_fields = ('title', 'isbn', 'author__name')
    filter_horizontal = ('genres',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(BorrowRequest)
class BorrowRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'status', 'requested_at', 'approved_at', 'returned_at')
    list_filter = ('status', 'requested_at', 'approved_at')
    search_fields = ('user__username', 'book__title')
    readonly_fields = ('requested_at',)
    
    def get_readonly_fields(self, request, obj=None):
        if obj and obj.status in ['APPROVED', 'RETURNED']:
            return self.readonly_fields + ('user', 'book')
        return self.readonly_fields


@admin.register(BookReview)
class BookReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__username', 'book__title')
    readonly_fields = ('created_at',)