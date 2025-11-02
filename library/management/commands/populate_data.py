from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from library.models import Author, Genre, Book

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create users
        if not User.objects.filter(username='librarian').exists():
            librarian = User.objects.create_user(
                username='librarian',
                email='librarian@library.com',
                password='librarian123',
                role='LIBRARIAN',
                first_name='John',
                last_name='Librarian'
            )
            self.stdout.write(f'Created librarian: {librarian.username}')

        if not User.objects.filter(username='student').exists():
            student = User.objects.create_user(
                username='student',
                email='student@library.com',
                password='student123',
                role='STUDENT',
                first_name='Jane',
                last_name='Student'
            )
            self.stdout.write(f'Created student: {student.username}')

        # Create genres
        genres_data = [
            'Fiction', 'Non-Fiction', 'Science Fiction', 'Fantasy', 
            'Mystery', 'Romance', 'Biography', 'History', 'Science', 'Technology'
        ]
        
        for genre_name in genres_data:
            genre, created = Genre.objects.get_or_create(name=genre_name)
            if created:
                self.stdout.write(f'Created genre: {genre.name}')

        # Create authors
        authors_data = [
            {'name': 'J.K. Rowling', 'bio': 'British author, best known for the Harry Potter series.'},
            {'name': 'George Orwell', 'bio': 'English novelist and essayist, journalist and critic.'},
            {'name': 'Agatha Christie', 'bio': 'English writer known for her detective novels.'},
            {'name': 'Stephen King', 'bio': 'American author of horror, supernatural fiction, suspense, and fantasy novels.'},
            {'name': 'Isaac Asimov', 'bio': 'American writer and professor of biochemistry, known for science fiction works.'},
        ]

        for author_data in authors_data:
            author, created = Author.objects.get_or_create(
                name=author_data['name'],
                defaults={'bio': author_data['bio']}
            )
            if created:
                self.stdout.write(f'Created author: {author.name}')

        # Create books
        books_data = [
            {
                'title': 'Harry Potter and the Philosopher\'s Stone',
                'author': 'J.K. Rowling',
                'genres': ['Fantasy', 'Fiction'],
                'isbn': '9780747532699',
                'total_copies': 5,
                'available_copies': 5
            },
            {
                'title': '1984',
                'author': 'George Orwell',
                'genres': ['Fiction', 'Science Fiction'],
                'isbn': '9780451524935',
                'total_copies': 3,
                'available_copies': 3
            },
            {
                'title': 'Murder on the Orient Express',
                'author': 'Agatha Christie',
                'genres': ['Mystery', 'Fiction'],
                'isbn': '9780062693662',
                'total_copies': 4,
                'available_copies': 4
            },
            {
                'title': 'The Shining',
                'author': 'Stephen King',
                'genres': ['Fiction'],
                'isbn': '9780307743657',
                'total_copies': 2,
                'available_copies': 2
            },
            {
                'title': 'Foundation',
                'author': 'Isaac Asimov',
                'genres': ['Science Fiction', 'Fiction'],
                'isbn': '9780553293357',
                'total_copies': 3,
                'available_copies': 3
            },
        ]

        for book_data in books_data:
            author = Author.objects.get(name=book_data['author'])
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                author=author,
                isbn=book_data['isbn'],
                defaults={
                    'total_copies': book_data['total_copies'],
                    'available_copies': book_data['available_copies']
                }
            )
            
            if created:
                # Add genres to the book
                for genre_name in book_data['genres']:
                    genre = Genre.objects.get(name=genre_name)
                    book.genres.add(genre)
                
                self.stdout.write(f'Created book: {book.title}')

        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with sample data!')
        )