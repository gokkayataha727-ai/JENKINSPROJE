import pytest
from app import app
import database

@pytest.fixture
def client():
    # Test öncesi veritabanını sıfırla
    database.init_db()
    
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index(client):
    """Kök dizin test ediliyor."""
    response = client.get('/')
    assert response.status_code == 200
    assert "Cafe API" in response.get_json()['message']

def test_get_menu(client):
    """Menü endpointi test ediliyor."""
    response = client.get('/menu')
    assert response.status_code == 200
    
    data = response.get_json()
    assert data['status'] == 'success'
    assert data['count'] == 5
    assert len(data['data']) == 5
    
    # İlk öğenin beklenen yapıda olduğunu kontrol et
    first_item = data['data'][0]
    assert 'name' in first_item
    assert 'category' in first_item
    assert 'price' in first_item
