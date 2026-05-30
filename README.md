# SOULUXE – Full Stack Luxury Fashion E-Commerce Platform

SOULUXE is a modern full-stack luxury fashion e-commerce platform designed to provide a seamless online shopping experience. The application enables users to browse products, manage shopping carts, place orders, and make secure online payments through an intuitive and responsive interface.

## Features

* User Authentication & Authorization
* Product & Category Management
* Dynamic Product Listings
* Shopping Cart Functionality
* Order Processing & Management
* Razorpay Payment Gateway Integration
* Responsive UI for Desktop & Mobile Devices
* RESTful API Architecture
* Secure Database Operations

## Tech Stack

### Backend

* FastAPI
* Python
* SQLAlchemy
* MySQL
* Pydantic

### Frontend

* HTML5
* CSS3
* Bootstrap
* JavaScript

### Payment Integration

* Razorpay
  
## Installation

### Clone Repository

```bash
git clone https://github.com/ajayykrishna40-create/souluxe-ecommerce-platform.git
cd souluxe-ecommerce-platform
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

Update database credentials in the configuration file and create the required MySQL database.

### Run Backend

```bash
uvicorn main:app --reload
```

Backend API:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

### Run Frontend

```bash
python -m http.server 5500
```

Frontend:

```text
http://localhost:5500
```

## Key Highlights

* Developed scalable REST APIs for e-commerce workflows.
* Implemented secure payment processing using Razorpay.
* Built responsive and interactive frontend interfaces.
* Designed relational database models for products, users, carts, and orders.
* Followed modular full-stack architecture for maintainability and scalability.

## Author

Ajay Krishna

---

