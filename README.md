# Inventory & Order Management System

## Overview

A backend application built with FastAPI that allows customers to browse products and place orders while allowing administrators and staff to manage products, inventory, orders, payments, reviews, notifications, and file uploads.

## Features

- JWT Authentication
- Role-Based Access Control
- Product Management
- Category Management
- Inventory Management
- Order Management
- Payment Management
- Product Reviews
- Notifications
- File Upload
- Dashboard & Reports

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT
- Pydantic

## Installation

### Clone the repository

git clone <repository-url>

### Create a virtual environment

python -m venv venv

### Activate the virtual environment

Windows:

venv\Scripts\activate

### Install dependencies

python -m pip install -r requirements.txt

### Configure environment variables

Create a .env file.

### Run migrations

alembic upgrade head

### Start the server

uvicorn app.main:app --reload

## API Documentation

http://127.0.0.1:8000/docs