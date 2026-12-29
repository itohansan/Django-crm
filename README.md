# Django CRM

A small customer records app. Staff sign in, then add, view, update and delete customers.

## Features

- Sign-up, sign-in and sign-out with Django's built-in authentication
- Customer list with a page for each record
- Forms to add and update customers
- Messages that confirm each action

## Built with

- Python and Django 4.2
- MySQL
- Bootstrap

## Run it locally

You need Python 3 and a MySQL server with an empty database called `dcrm_db`.

```bash
git clone https://github.com/itohansan/Django-crm.git
cd Django-crm
python3 -m venv virt
source virt/bin/activate
pip install "Django>=4.2,<5" mysqlclient
```

The secret key and database login come from environment variables:

```bash
export DJANGO_SECRET_KEY="any-long-random-text"
export DB_USER="your-mysql-user"
export DB_PASSWORD="your-mysql-password"
```

Create the tables and start the app:

```bash
python manage.py migrate
python manage.py runserver
```

Open http://localhost:8000.

## Known issues

- There are no automated tests.
