import requests
import json

BASE_URL = 'http://127.0.0.1:8000/api'

def test_api():
    print("=== Library Management System API Test ===\n")
    
    # Test user registration
    print("1. Testing User Registration...")
    register_data = {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'testpass123',
        'password_confirm': 'testpass123',
        'role': 'STUDENT',
        'first_name': 'Test',
        'last_name': 'User'
    }
    
    try:
        response = requests.post(f'{BASE_URL}/register/', json=register_data)
        if response.status_code == 201:
            print("✓ User registration successful")
        else:
            print(f"✗ User registration failed: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"✗ Registration error: {e}")
    
    # Test login
    print("\n2. Testing Login...")
    login_data = {
        'username': 'student',
        'password': 'student123'
    }
    
    try:
        response = requests.post(f'{BASE_URL}/token/', json=login_data)
        if response.status_code == 200:
            tokens = response.json()
            access_token = tokens['access']
            print("✓ Login successful")
            
            # Set headers for authenticated requests
            headers = {'Authorization': f'Bearer {access_token}'}
            
            # Test books list
            print("\n3. Testing Books List...")
            response = requests.get(f'{BASE_URL}/books/', headers=headers)
            if response.status_code == 200:
                books = response.json()
                print(f"✓ Found {len(books['results'])} books")
                for book in books['results'][:3]:  # Show first 3 books
                    print(f"  - {book['title']} by {book['author_name']}")
            else:
                print(f"✗ Books list failed: {response.status_code}")
            
            # Test authors list
            print("\n4. Testing Authors List...")
            response = requests.get(f'{BASE_URL}/authors/', headers=headers)
            if response.status_code == 200:
                authors = response.json()
                print(f"✓ Found {len(authors['results'])} authors")
                for author in authors['results'][:3]:
                    print(f"  - {author['name']} ({author['books_count']} books)")
            else:
                print(f"✗ Authors list failed: {response.status_code}")
            
            # Test genres list
            print("\n5. Testing Genres List...")
            response = requests.get(f'{BASE_URL}/genres/', headers=headers)
            if response.status_code == 200:
                genres = response.json()
                print(f"✓ Found {len(genres['results'])} genres")
                for genre in genres['results'][:5]:
                    print(f"  - {genre['name']} ({genre['books_count']} books)")
            else:
                print(f"✗ Genres list failed: {response.status_code}")
            
            # Test borrow request
            print("\n6. Testing Borrow Request...")
            borrow_data = {'book_id': 1}
            response = requests.post(f'{BASE_URL}/borrow/', json=borrow_data, headers=headers)
            if response.status_code == 201:
                print("✓ Borrow request created successfully")
                borrow_request = response.json()
                print(f"  - Request ID: {borrow_request['id']}")
                print(f"  - Book: {borrow_request['book']['title']}")
                print(f"  - Status: {borrow_request['status']}")
            else:
                print(f"✗ Borrow request failed: {response.status_code}")
                print(response.json())
            
            # Test borrow requests list
            print("\n7. Testing Borrow Requests List...")
            response = requests.get(f'{BASE_URL}/borrow/list/', headers=headers)
            if response.status_code == 200:
                requests_data = response.json()
                print(f"✓ Found {len(requests_data['results'])} borrow requests")
                for req in requests_data['results']:
                    print(f"  - {req['book']['title']} - {req['status']}")
            else:
                print(f"✗ Borrow requests list failed: {response.status_code}")
                
        else:
            print(f"✗ Login failed: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"✗ Login error: {e}")
    
    print("\n=== API Test Complete ===")

if __name__ == '__main__':
    test_api()