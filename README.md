# Product Manager — Multi-User Product Management System

A multi-user product management web application built with **Flask**, following the **Application Factory + Blueprint** layered architecture. It supports user registration and login, session management, product CRUD operations, and creator-based ownership access control.

> It uses **SQLite** by default out of the box for local development, and also supports switching to PostgreSQL via the `DATABASE_URL` environment variable.

## Core Features

* **User Authentication & Session Management**
  * User registration (with username/email uniqueness validation) and login (with *Remember Me* support)
  * Passwords are hashed using `Werkzeug` (`String(256)`) and never stored in plain text
  * Route protection (`@login_required`) and automatic session refresh/expiration powered by `Flask-Login`
  * Safe `next` parameter validation on login redirects to prevent Open Redirect vulnerabilities
* **Product Management (CRUD)**
  * View product listings, add new products (automatically linked to the creator's `user_id`), edit, and delete products
  * Form field type conversion, data validation, and CSRF protection powered by `Flask-WTF` / `WTForms`
  * Consistent `productname` field naming between `Product` model and `product_form` for automatic pre-filling on edit pages
* **Access Control**
  * Edit and delete operations enforce resource ownership checks (only the creator can modify or delete their own product)

## Tech Stack

* **Backend Framework**: Flask, Blueprint
* **Database & ORM**: SQLite (default) / PostgreSQL (optional), Flask-SQLAlchemy
* **Authentication & Security**: Flask-Login, Flask-WTF / WTForms, Werkzeug Security
* **Templating**: Jinja2 + HTML (`templates/`)

## Project Structure

```text
ProductManager/
├── app/
│   ├── __init__.py      # Application factory create_app(), initializes extensions, registers blueprints, creates tables
│   ├── extensions.py    # Centralized db and login_manager instances (avoids circular imports)
│   ├── models.py        # User and Product database models and user_loader
│   ├── forms.py         # Login, registration, and product forms with custom validators
│   ├── route.py         # main blueprint routes and business logic
│   └── templates/       # Jinja2 HTML templates
├── config.py            # Environment configuration (SECRET_KEY, DB URI, Session policy)
├── run.py               # Local entry point
├── requirements.txt     # Project dependencies
└── README.md
```

## Quick Start (Local Development)

### 1. Clone the Repository & Create a Virtual Environment

```bash
git clone https://github.com/BryantChen0/ProductManagerPrivate.git
cd ProductManager

python -m venv venv
```

Activate the virtual environment:

* **Windows (PowerShell)**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
* **macOS / Linux**:
  ```bash
  source venv/bin/activate
  ```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note**: SQLite is used by default locally, so you do not need to install PostgreSQL or `psycopg2-binary`. If you are using an older `requirements.txt` that includes production dependencies, you can remove `psycopg2-binary` and `gunicorn` before installing.

### 3. Configure Environment Variables (Optional)

The project includes default settings for local development and runs without extra configuration. To customize the secret key or switch databases, set the following environment variables:

```bash
# macOS / Linux
export SECRET_KEY="your-random-secret-key"
export DATABASE_URL="sqlite:///products.db"
export PORT=5000

# Windows (PowerShell)
$env:SECRET_KEY="your-random-secret-key"
$env:DATABASE_URL="sqlite:///products.db"
$env:PORT="5000"
```

### 4. Run the Application

```bash
python run.py
```

Open your browser and visit: `http://127.0.0.1:5000`

On the first launch, the application automatically calls `db.create_all()` within the app context to create the database tables.

## Main Routes

| Route | Method(s) | Auth Required | Description |
| :--- | :--- | :--- | :--- |
| `/` | GET | No | Home page |
| `/register` | GET, POST | No | User registration (with duplicate checks) |
| `/login` | GET, POST | No | User login |
| `/logout` | GET | No | Log out |
| `/products` | GET | Yes | View product list |
| `/add_products` | GET, POST | Yes | Add a new product |
| `/edit_product/<id>` | GET, POST | Yes | Edit a product (creator only) |
| `/delete_product/<id>` | GET | Yes | Delete a product (creator only) |