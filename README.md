# Product Management FastAPI Application

This project is a full-stack product management application built with **FastAPI** (Python) for the backend and **React** for the frontend. It provides a RESTful API for managing products and a user-friendly web interface for interacting with the product database.

---

## Features

- **CRUD Operations**: Create, Read, Update, and Delete products.
- **Database Integration**: Uses SQLAlchemy ORM with PostgreSQL.
- **CORS Enabled**: Allows frontend-backend communication.
- **Initial Data Population**: Preloads sample products if the database is empty.
- **Frontend**: React-based UI for managing products.

---

## Project Structure

```
.
├── config.py
├── database_models.py
├── main.py
├── models.py
├── .env
├── frontend/
│   ├── package.json
│   ├── public/
│   └── src/
└── myenv/ (Python virtual environment)
```

---

## Backend Setup

### 1. Prerequisites

- Python 3.8+
- PostgreSQL database
- [pip](https://pip.pypa.io/en/stable/)

### 2. Clone the Repository

```sh
git clone <your-repo-url>
cd <project-folder>
```

### 3. Create and Activate Virtual Environment

```sh
python -m venv myenv
# On Windows:
myenv\Scripts\activate
# On macOS/Linux:
source myenv/bin/activate
```

### 4. Install Dependencies

```sh
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/<your_db_name>
```

### 6. Run the Backend Server

```sh
uvicorn main:app --reload
```

The API will be available at [http://localhost:8000](http://localhost:8000).

---

## Frontend Setup

### 1. Install Node.js and npm

Download from [nodejs.org](https://nodejs.org/).

### 2. Install Frontend Dependencies

```sh
cd frontend
npm install
```

### 3. Start the Frontend Development Server

```sh
npm start
```

The React app will be available at [http://localhost:3000](http://localhost:3000).

---

## API Endpoints

- `GET /products` — List all products
- `GET /products/{product_id}` — Get product by ID
- `POST /products` — Add a new product
- `PUT /products/{product_id}` — Update a product
- `PATCH /products/{product_id}` — Partially update a product
- `DELETE /products/{product_id}` — Delete a product

---

## How It Works

- The backend initializes the database and populates it with sample products if empty.
- The frontend communicates with the backend API to display and manage products.
- All changes in the frontend are reflected in the backend database.

---

## License

This project is licensed under the MIT License.

---

## Author

- Suyash Khandalkar
