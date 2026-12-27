Project Name: GameStore


Requirements:

- Python 3.x
- Django 6.0.2


Setup Instructions:

1. Create a virtual environment
   python -m venv env

2. Activate the virtual environment
   env\Scripts\activate

3. Install required packages
   pip install -r requirements.txt

4. Apply migrations
   python manage.py migrate

5. Run the development server
   python manage.py runserver

After running the server, open the browser and go to:
   http://127.0.0.1:8000/

## Admin Panel

To access the Django admin panel:

1. Run the following command:
   python manage.py createsuperuser

2. Enter your desired username, email, and password.

3. Visit:
   http://127.0.0.1:8000/admin/