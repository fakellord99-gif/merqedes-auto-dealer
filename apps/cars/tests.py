"""Cars app tests - API list and detail."""
import pytest
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
class TestCarAPI:
    def test_list_cars_empty(self, api_client):
        url = reverse('car-list')
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['results'] == []  # paginated

    def test_list_cars_with_data(self, api_client, car):
        url = reverse('car-list')
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) >= 1
        assert response.data['results'][0]['vin'] == car.vin

    def test_car_detail(self, api_client, car):
        url = reverse('car-detail', args=[car.pk])
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['vin'] == car.vin
        assert 'car_model' in response.data

    def test_brands_list(self, api_client):
        url = reverse('brand-list')
        response = api_client.get(url)
        assert response.status_code == status.HTTP_200_OK
