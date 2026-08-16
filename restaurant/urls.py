from django.urls import path

from rest_framework.authtoken.views import obtain_auth_token

from .views import (
    MenuListCreateView,
    MenuDetailView,
    BookingListCreateView,
    BookingDetailView,
    RegistrationView,
)


urlpatterns = [
    path('menu/', MenuListCreateView.as_view(), name='menu-list'),
    path('menu/<int:pk>/', MenuDetailView.as_view(), name='menu-detail'),

    path('bookings/', BookingListCreateView.as_view(), name='booking-list'),
    path('bookings/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),

    path('registration/', RegistrationView.as_view(), name='registration'),
    path('token/', obtain_auth_token, name='token'),
]