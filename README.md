Finance Data Processing \& Access Control Backend



A Finance Dashboard Backend built using Django REST Framework that provides financial records management, role-based access control, and dashboard analytics APIs.



This project demonstrates backend architecture, API design, data modeling, and access control logic.



Features

User \& Role Management

Custom User Model

Role Based Access Control

Admin, Analyst, Viewer Roles

User Status Management

Financial Records Management

Create Financial Records

View Financial Records

Update Records

Delete Records

Filter Records

Financial Record Fields

Amount

Transaction Type (Income / Expense)

Category

Date

Notes

Dashboard Summary APIs



The system provides analytics endpoints:



Total Income

Total Expense

Net Balance

Category-wise totals

Recent transactions



Example Response:



{

&#x20; "total\_income": 50000,

&#x20; "total\_expense": 4000,

&#x20; "net\_balance": 46000

}

Role Based Access Control

Role	Permissions

Admin	Full CRUD access

Analyst	Read-only access

Viewer	Read-only access

Tech Stack

Python

Django

Django REST Framework

SQLite (Default)

Project Structure

finance-dashboard-backend

│

├── core

├── users

├── finance

├── dashboard

├── manage.py

└── requirements.txt

API Endpoints

Financial Records

Get All Records

GET /api/finance/records/

Create Record

POST /api/finance/records/

Update Record

PUT /api/finance/records/{id}/

Delete Record

DELETE /api/finance/records/{id}/

Dashboard Summary

GET /summary/



Returns:



Total Income

Total Expense

Net Balance

Category Summary

Recent Transactions

Setup Instructions

Clone Repository

git clone https://github.com/YOUR\_USERNAME/finance-dashboard-backend.git

Create Virtual Environment

python -m venv venv

Activate Virtual Environment



Windows



venv\\Scripts\\activate

Install Dependencies

pip install -r requirements.txt

Run Migrations

python manage.py migrate

Create Superuser

python manage.py createsuperuser

Run Server

python manage.py runserver

Access Application



Admin Panel



http://127.0.0.1:8000/admin/



API Endpoint



http://127.0.0.1:8000/api/finance/records/



Dashboard Summary



http://127.0.0.1:8000/summary/

Optional Enhancements

JWT Authentication

Pagination

Search Filtering

Soft Delete

Unit Tests

API Documentation

Evaluation Highlights



This project demonstrates:



Backend Architecture Design

Role Based Access Control

Financial Data Processing

REST API Development

Dashboard Analytics

Clean Code Structure

Author



Mahesh

Backend Developer

Django | Python | REST APIs

