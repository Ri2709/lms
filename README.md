<<<<<<< HEAD
# Library Management System API

![Django](https://img.shields.io/badge/Django-5.2.5-green.svg)
![DRF](https://img.shields.io/badge/DRF-3.16.1-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)

A comprehensive RESTful API for managing library operations including books, authors, borrowing, and reviews built with Django and Django REST Framework.

## 🌟 Features

- **Complete Library Management**: Books, Authors, Genres, Borrowing System
- **Role-Based Access**: Student and Librarian permissions
- **JWT Authentication**: Secure token-based authentication
- **Advanced Filtering**: Search and filter by multiple criteria
- **API Documentation**: Interactive Swagger/OpenAPI docs
- **Admin Interface**: Full Django admin panel
- **Production Ready**: Comprehensive error handling and validation

## Features

- **User Management**: Student and Librarian roles with JWT authentication
- **Book Management**: CRUD operations for books, authors, and genres
- **Borrowing System**: Request, approve, reject, and return books
- **Review System**: Users can rate and review books
- **Advanced Filtering**: Search and filter books by various criteria
- **API Documentation**: Swagger/OpenAPI documentation
- **Admin Interface**: Django admin for easy management

## Tech Stack

- **Backend**: Django 5.2.5
- **API**: Django REST Framework 3.16.1
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: SQLite (default, easily configurable for MySQL/PostgreSQL)
- **Documentation**: drf-yasg (Swagger/OpenAPI)
- **Filtering**: django-filter

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd library-management-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv lms_env
   source lms_env/bin/activate  # On Windows: lms_env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate sample data (optional)**
   ```bash
   python manage.py populate_data
   ```

7. **Run the server**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Authentication
- `POST /api/register/` - User registration
- `POST /api/token/` - Get JWT tokens (login)
- `POST /api/token/refresh/` - Refresh JWT token

### Books
- `GET /api/books/` - List all books (with filtering)
- `GET /api/books/{id}/` - Retrieve book details
- `POST /api/books/` - Add a book (librarian only)
- `PUT /api/books/{id}/` - Update a book (librarian only)
- `DELETE /api/books/{id}/` - Delete a book (librarian only)

### Authors & Genres
- `GET /api/authors/` - List authors
- `POST /api/authors/` - Create author (librarian only)
- `GET /api/genres/` - List genres
- `POST /api/genres/` - Create genre (librarian only)

### Borrow Requests
- `POST /api/borrow/` - Request to borrow a book (student only)
- `GET /api/borrow/list/` - List borrow requests
- `PATCH /api/borrow/{id}/approve/` - Approve request (librarian only)
- `PATCH /api/borrow/{id}/reject/` - Reject request (librarian only)
- `PATCH /api/borrow/{id}/return/` - Mark book as returned (librarian only)

### Reviews
- `POST /api/books/{book_id}/reviews/` - Add review
- `GET /api/books/{book_id}/reviews/` - List book reviews
- `GET /api/books/{book_id}/reviews/{id}/` - Get specific review
- `PUT /api/books/{book_id}/reviews/{id}/` - Update review (owner only)
- `DELETE /api/books/{book_id}/reviews/{id}/` - Delete review (owner only)

## API Documentation

Once the server is running, you can access the interactive API documentation:

- **Swagger UI**: http://127.0.0.1:8000/swagger/
- **ReDoc**: http://127.0.0.1:8000/redoc/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## User Roles

### Student
- Register and login
- Browse books, authors, and genres
- Request to borrow books
- View their borrow history
- Add reviews for books

### Librarian
- All student permissions
- Add, edit, and delete books
- Create authors and genres
- Approve/reject borrow requests
- Mark books as returned
- View all borrow requests

## Sample Data

The system comes with sample data including:
- **Users**: librarian (password: librarian123), student (password: student123)
- **Books**: Harry Potter, 1984, Murder on the Orient Express, The Shining, Foundation
- **Authors**: J.K. Rowling, George Orwell, Agatha Christie, Stephen King, Isaac Asimov
- **Genres**: Fiction, Science Fiction, Fantasy, Mystery, etc.

## API Usage Examples

### 1. User Registration
```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newuser",
    "email": "user@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123",
    "role": "STUDENT",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### 2. Login
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "student",
    "password": "student123"
  }'
```

### 3. List Books (with authentication)
```bash
curl -X GET http://127.0.0.1:8000/api/books/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Borrow a Book
```bash
curl -X POST http://127.0.0.1:8000/api/borrow/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"book_id": 1}'
```

### 5. Filter Books
```bash
# Filter by author
curl -X GET "http://127.0.0.1:8000/api/books/?author=Orwell" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Filter by genre
curl -X GET "http://127.0.0.1:8000/api/books/?genre=Fiction" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Search by title
curl -X GET "http://127.0.0.1:8000/api/books/?search=Harry" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Testing

Run the included test scripts to verify API functionality:

```bash
# Test basic API endpoints
python test_api.py

# Test librarian-specific functionality
python test_librarian_api.py
```

## Models Overview

### User
- Extends Django's AbstractUser
- Additional field: `role` (STUDENT/LIBRARIAN)

### Author
- `name`: Author's full name
- `bio`: Optional biography

### Genre
- `name`: Genre name (unique)

### Book
- `title`: Book title
- `author`: Foreign key to Author
- `genres`: Many-to-many relationship with Genre
- `isbn`: Unique ISBN number
- `available_copies`: Currently available copies
- `total_copies`: Total copies in library

### BorrowRequest
- `book`: Foreign key to Book
- `user`: Foreign key to User
- `status`: PENDING/APPROVED/REJECTED/RETURNED
- Timestamps for request, approval, and return

### BookReview
- `user`: Foreign key to User
- `book`: Foreign key to Book
- `rating`: Integer (1-5)
- `comment`: Review text

## Advanced Features

### Permissions
- Custom permission classes for role-based access control
- `IsLibrarian`: Only librarians can perform certain actions
- `IsStudent`: Only students can borrow books
- `IsOwnerOrReadOnly`: Users can only edit their own reviews

### Filtering & Search
- Filter books by author, genre, availability
- Search books by title, author name, or ISBN
- Pagination support for large datasets

### Signals
- Automatic book count updates when requests are approved/returned
- Timestamp management for borrow requests

### Validation
- Ensure available copies don't exceed total copies
- Prevent duplicate borrow requests
- Validate rating ranges (1-5)

## Configuration

### Database
The project uses SQLite by default. To use MySQL or PostgreSQL, update `DATABASES` in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'library_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### JWT Settings
JWT token lifetimes can be configured in `settings.py`:

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
}
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License.
=======
# library-Mangament-System
>>>>>>> c7b5b4908ed507d75d88c2569f0548e4fca29627
