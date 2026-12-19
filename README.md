# Django Donation Tracker

Django donation tracker with per-donor and per-month totals and CSV export. Intended for demo data only, not for storing real donor records.

## Features
- Donors and donations (amount, purpose, payment method, date) managed in the Django admin
- Report page with totals per donor, totals per month and the grand total
- One-click CSV export of all donations at /donations/export.csv

## How to use
These are the app files. Drop them into a Django project (tested with Django 6.1 on Python 3.13):

~~~
django-admin startproject mysite && cd mysite
python manage.py startapp donations
# copy models.py, views.py, urls.py, admin.py and the templates/ folder from this repo into donations/
~~~

In mysite/settings.py add "donations" to INSTALLED_APPS. In mysite/urls.py add:

~~~
path("donations/", include("donations.urls")),
~~~

~~~
python manage.py makemigrations donations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
~~~

Open http://127.0.0.1:8000/donations/ and add data in the admin at http://127.0.0.1:8000/admin/.
