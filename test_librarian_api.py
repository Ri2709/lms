import requests
import json

BASE_URL = 'http://127.0.0.1:8000/api'

def test_librarian_api():
    print("=== Librarian API Test ===\n")
    
    # Login as librarian
    print("1. Testing Librarian Login...")
    login_data = {
        'username': 'librarian',
        'password': 'librarian123'
    }
    
    try:
        response = requests.post(f'{BASE_URL}/token/', json=login_data)
        if response.status_code == 200:
            tokens = response.json()
            access_token = tokens['access']
            print("✓ Librarian login successful")
            
            headers = {'Authorization': f'Bearer {access_token}'}
            
            # Test creating a new author
            print("\n2. Testing Author Creation...")
            author_data = {
                'name': 'Test Author',
                'bio': 'A test author for API testing'
            }
            response = requests.post(f'{BASE_URL}/authors/', json=author_data, headers=headers)
            if response.status_code == 201:
                author = response.json()
                print(f"✓ Author created: {author['name']}")
                author_id = author['id']
            else:
                print(f"✗ Author creation failed: {response.status_code}")
                return
            
            # Test creating a new genre
            print("\n3. Testing Genre Creation...")
            genre_data = {'name': 'Test Genre'}
            response = requests.post(f'{BASE_URL}/genres/', json=genre_data, headers=headers)
            if response.status_code == 201:
                genre = response.json()
                print(f"✓ Genre created: {genre['name']}")
                genre_id = genre['id']
            else:
                print(f"✗ Genre creation failed: {response.status_code}")
                return
            
            # Test creating a new book
            print("\n4. Testing Book Creation...")
            book_data = {
                'title': 'Test Book',
                'author': author_id,
                'genres': [genre_id],
                'isbn': '9781234567890',
                'total_copies': 3,
                'available_copies': 3
            }
            response = requests.post(f'{BASE_URL}/books/', json=book_data, headers=headers)
            if response.status_code == 201:
                book = response.json()
                print(f"✓ Book created: {book['title']}")
                book_id = book['id']
            else:
                print(f"✗ Book creation failed: {response.status_code}")
                print(response.json())
                return
            
            # Test viewing all borrow requests
            print("\n5. Testing All Borrow Requests (Librarian View)...")
            response = requests.get(f'{BASE_URL}/borrow/list/', headers=headers)
            if response.status_code == 200:
                requests_data = response.json()
                print(f"✓ Found {len(requests_data['results'])} borrow requests")
                
                if requests_data['results']:
                    request_id = requests_data['results'][0]['id']
                    
                    # Test approving a borrow request
                    print(f"\n6. Testing Borrow Request Approval (ID: {request_id})...")
                    response = requests.patch(f'{BASE_URL}/borrow/{request_id}/approve/', headers=headers)
                    if response.status_code == 200:
                        approved_request = response.json()
                        print(f"✓ Request approved: {approved_request['status']}")
                        
                        # Test returning a book
                        print(f"\n7. Testing Book Return (ID: {request_id})...")
                        response = requests.patch(f'{BASE_URL}/borrow/{request_id}/return/', headers=headers)
                        if response.status_code == 200:
                            returned_request = response.json()
                            print(f"✓ Book returned: {returned_request['status']}")
                        else:
                            print(f"✗ Book return failed: {response.status_code}")
                    else:
                        print(f"✗ Request approval failed: {response.status_code}")
                        print(response.json())
            else:
                print(f"✗ Borrow requests list failed: {response.status_code}")
            
            # Test book filtering
            print("\n8. Testing Book Filtering...")
            response = requests.get(f'{BASE_URL}/books/?author=Test Author', headers=headers)
            if response.status_code == 200:
                books = response.json()
                print(f"✓ Found {len(books['results'])} books by Test Author")
            else:
                print(f"✗ Book filtering failed: {response.status_code}")
                
        else:
            print(f"✗ Librarian login failed: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print("\n=== Librarian API Test Complete ===")

if __name__ == '__main__':
    test_librarian_api()