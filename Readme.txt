Little Lemon Restaurant - Back-end Capstone Project

API paths for testing:

/api/menu/
/api/bookings/
/api/bookings/<id>/
/api/registration/
/api/token/

Authentication:
The booking APIs require Token Authentication.

For authenticated requests use:

Authorization: Token <token>

To obtain a token:

POST /api/token/

Example registration:

POST /api/registration/

Example booking:

POST /api/bookings/