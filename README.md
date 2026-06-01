# CodeAlpha_URLShortener

## Task Information

**Internship:** CodeAlpha Backend Development Internship

**Task:** Task 1 - Simple URL Shortener

## Project Description

This project is a Simple URL Shortener developed using Flask and SQLite.

The application allows users to submit long URLs and generates unique short URLs. When a user accesses a short URL, the application automatically redirects them to the original website.

The project demonstrates backend development concepts such as API routing, database management, URL redirection, CRUD operations, and frontend-backend integration.

## Features

* Generate unique short URLs
* Redirect shortened URLs to original URLs
* Store URL mappings using SQLite database
* Delete existing shortened URLs
* Copy shortened URLs with a single click
* Modern and responsive user interface
* Automatic unique short code generation

## Technologies Used

### Backend

* Python
* Flask

### Database

* SQLite

### Frontend

* HTML
* CSS
* JavaScript

## Project Structure

```text
CodeAlpha_URLShortener/
│
├── app.py
├── templates/
│   └── index.html
├── urls.db
├── .gitignore
└── README.md
```

## Installation and Setup

### Clone Repository
```
git clone https://github.com/Madhuri1313/url_shortener.git
```

### Install Dependencies

```bash
pip install flask
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

## How It Works

1. User enters a long URL.
2. Flask generates a unique short code.
3. URL mapping is stored in SQLite database.
4. A shortened URL is created.
5. Users can copy the shortened URL.
6. Accessing the shortened URL redirects to the original website.
7. Users can delete unwanted URL entries.

## Learning Outcomes

Through this project, I learned:

* Flask routing and request handling
* Database operations using SQLite
* URL redirection mechanisms
* CRUD operations
* Frontend and backend integration
* Git and GitHub project management

## Future Improvements

* User authentication
* URL analytics and click tracking
* Custom short URLs
* QR code generation
* Public deployment using Render

## Author

Madhuri Shankar

## Internship

Submitted as part of the CodeAlpha Backend Development Internship Program.
