# FastAPI CRUD Project (Users & Orders)

A simple **FastAPI** project that demonstrates CRUD operations for `Users` and their related `Orders` using **SQLAlchemy ORM** and **PostgreSQL**.

---

## 🚀 Features
- User Management (Create, Read, Update, Delete)
- Order Management (Create, Read, Update, Delete)
- Relationship: **One User → Many Orders**
- RESTful API with automatic **Swagger UI**
- **PostgreSQL** as database
- **SQLAlchemy ORM** models with **Pydantic** schemas

---

## 📂 Project Structure

fast-api/
│
├── main.py # FastAPI app & endpoints
├── crud.py # Database operations (CRUD logic)
├── models.py # SQLAlchemy models (User & Order)
├── schemas.py # Pydantic schemas for validation
├── database.py # Database connection setup
├── requirements.txt # Project dependencies
└── README.md # Project documentation


---

## ⚙️ Installation & Setup

1. **Clone the repository**
   git clone https://github.com/itsAttaullah/FastAPI.git
   cd FastAPI
2. **Create & activate virtual environment**
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
3. **Install dependencies**
    pip install -r requirements.txt
4.  **Configure PostgreSQL**

    Create a database crud in PostgreSQL
    Update credentials inside database.py:
    SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://postgres:yourpassword@localhost:5432/crud"
5.  **Run the server**
     uvicorn main:app --reload
📌 API Endpoints
   | Method | Endpoint            | Description         |
| ------ | ------------------- | ------------------- |
| POST   | `/user/create`      | Create a new user   |
| GET    | `/users/{user_id}`  | Get user by ID      |
| PUT    | `/user/update/{id}` | Update a user by ID |
| DELETE | `/user/delete/{id}` | Delete a user by ID |

📦 Orders
  | Method | Endpoint             | Description           |
| ------ | -------------------- | --------------------- |
| POST   | `/order/create`      | Create a new order    |
| GET    | `/orders/{order_id}` | Get order by ID       |
| PUT    | `/order/update/{id}` | Update an order by ID |
| DELETE | `/order/delete/{id}` | Delete an order by ID |
