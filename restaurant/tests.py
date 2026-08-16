from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status

from .models import Menu, Booking


class MenuModelTest(TestCase):

    def test_menu_creation(self):
        menu = Menu.objects.create(
            title="Margherita Pizza",
            price=12.50,
            inventory=20,
            description="Fresh tomato and mozzarella"
        )

        self.assertEqual(menu.title, "Margherita Pizza")
        self.assertEqual(menu.inventory, 20)


class BookingModelTest(TestCase):

    def test_booking_creation(self):
        booking = Booking.objects.create(
            name="Test User",
            no_of_guests=2,
            booking_date="2026-08-20T19:00:00",
            comment="Window table"
        )

        self.assertEqual(booking.name, "Test User")
        self.assertEqual(booking.no_of_guests, 2)


class MenuAPITest(APITestCase):

    def test_get_menu(self):
        Menu.objects.create(
            title="Pizza",
            price=10.00,
            inventory=10,
            description="Italian pizza"
        )

        response = self.client.get("/api/menu/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class BookingAPITest(APITestCase):

    def test_create_booking(self):
        data = {
            "name": "John",
            "no_of_guests": 2,
            "booking_date": "2026-08-20T19:00:00",
            "comment": "Test booking"
        }

        response = self.client.post(
            "/api/bookings/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)


class RegistrationAPITest(APITestCase):

    def test_registration(self):
        data = {
            "username": "newuser",
            "password": "TestPassword123"
        }

        response = self.client.post(
            "/api/registration/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            User.objects.filter(username="newuser").exists()
        )