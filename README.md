# Sri Murugan Cycles

Sri Murugan Cycles is a Django-based workshop management system for a bicycle retail and repair business. It provides a central interface for staff to manage customer bookings, monitor repair progress, record payments, and maintain an overview of workshop activity.

## Business Problem

Cycle workshops often track repair bookings, cycle details, customer information, costs, and delivery status across paper registers or disconnected spreadsheets. This can cause duplicate bookings, missing repair information, and unclear workshop status.

This project provides a single role-protected application for creating and tracking repair bookings and viewing daily workshop activity.

## Features

- Staff authentication and protected workshop screens
- Dashboard summary for today's bookings and repair status
- Recent booking overview
- Customer creation and reuse by phone number
- Cycle brand, model, colour, identifier, and repair details
- Repair categories for general service, brakes, chain, tyres, gears, and other work
- Duplicate active-booking detection
- Estimated cost and advance payment recording
- Expected delivery date tracking
- Service status workflow:
  - Booked
  - In Progress
  - Ready for Delivery
  - Delivered
  - Cancelled
- Unique generated service tokens
- Django administration interface
- Customer, cycle product, spare-part, stock transaction, and service booking models

## Technology Stack

- Python
- Django 5.2
- MySQL
- mysqlclient
- python-dotenv
- HTML and Bootstrap

## Project Structure

```text
Sri_Murugan_Cycles/
├── config/                 # Django project settings and URLs
├── workshop/               # Workshop application
│   ├── migrations/         # Database migrations
│   ├── templates/          # Django templates
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── README.md
```

## Screenshots

The following screenshot placeholders can be replaced with real application captures:

### Login

![Login screen](docs/screenshots/login.png)

### Workshop Dashboard

![Workshop dashboard](docs/screenshots/dashboard.png)

### New Repair Booking

![New repair booking](docs/screenshots/new-booking.png)

### Booking Confirmation

![Booking confirmation](docs/screenshots/booking-success.png)

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd Sri_Murugan_Cycles
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root. Do not commit this file.

```dotenv
SECRET_KEY=<generate-a-long-random-secret-key>
DB_NAME=sri_murugan_cycles
DB_USER=<database-user>
DB_PASSWORD=<database-password>
DB_HOST=127.0.0.1
DB_PORT=3306
```

Generate and configure a new Django `SECRET_KEY` before deployment. The current development configuration must not be reused for production.

### 5. Create the MySQL database

Create an empty MySQL database using the database name configured in `.env`, then ensure the configured database user has permission to access it.

### 6. Run migrations

```powershell
python manage.py migrate
```

### 7. Create a staff account

```powershell
python manage.py createsuperuser
```

### 8. Start the development server

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` and sign in.

## Testing

Run the Django test suite with:

```powershell
python manage.py test
```

## Security Before Publishing

- A new Django secret key must replace the development key.
- Rotate the local MySQL credentials and add the project `.env` and `credential.txt` files to Git ignore.
- Set `DEBUG=False` and configure `ALLOWED_HOSTS` for production.
- Use HTTPS and appropriate database and deployment access controls.

## Future Enhancements

- Spare-part inventory alerts and stock reporting
- Customer notifications by SMS or WhatsApp
- Printable booking and invoice documents
- Bike images and repair history attachments
- Staff roles and workshop-specific permissions
- Service status updates through a customer-facing tracking page
- Sales, payment, and accounting reports
- REST API or mobile application integration
- Automated tests for booking, inventory, and authentication workflows
- Production deployment configuration for a cloud hosting provider

## License

License information has not yet been specified.
