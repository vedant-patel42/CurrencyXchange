# CurrencyXchange

CurrencyXchange is a backend-focused currency exchange and wallet system that allows users to manage multi-currency wallets, convert currencies using predefined exchange rates, and transfer money between users atomically while maintaining a transaction ledger for auditability.

The system is designed with correctness, consistency, and safety as first-class concerns, similar to real-world financial systems.

---

## 1. What the App Is About

CurrencyXchange provides the following capabilities:

- User authentication using JWT (signup and login)
- Multi-currency wallet management (one wallet per currency per user)
- Currency conversion using predefined exchange rates
- Atomic money transfers between users across different currencies
- Transaction ledger to track all balance changes
- User profile photo upload
- REST APIs tested via Postman

All balance changes are performed atomically and recorded in a transaction ledger to ensure consistency and traceability.

---

## 2. Assumptions Made

The following assumptions were made during design and implementation:

- Exchange rates are predefined and stored in the database (not fetched from live APIs)
- Currency codes follow standard ISO-like formats (e.g., USD, INR, EUR)
- One wallet exists per user per currency
- Wallet balances cannot be modified directly via APIs
- All monetary values use decimal arithmetic to avoid floating-point errors
- Authentication is stateless and handled via short-lived JWT access tokens
- Profile photos are stored locally on disk for simplicity
- PostgreSQL is available locally for development and testing
- This is a backend-focused assignment; frontend UI is intentionally minimal

---

## 3. How to Run the Project (For a Junior Developer)

### Prerequisites

- Python 3.10+
- PostgreSQL
- Git
- Postman

---

### Step 1: Clone the Repository

```bash
git clone https://github.com/vedant-patel42/CurrencyXchange.git
cd CurrencyXchange
```

### Step 2: Create and Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create Databases

## Create two PostgreSQL databases:

```bash
CREATE DATABASE currency_exchange;
CREATE DATABASE currency_exchange_test;
```

### Step 5: Configure Database Connection

## Update the database URL in app/core/database.py if needed:

postgresql://postgres:password@localhost:5432/currency_exchange

### Step 6: Run Database Migrations

```bash
alembic upgrade head
```

### Step 7: Seed Initial Data (Currencies & Exchange Rates)

```bash
python -m app.scripts.seed_currencies
```

### Step 8: Run the Application

```bash
uvicorn app.main:app --reload
```

## The API will be available at:

http://localhost:8000

## Swagger UI:

http://localhost:8000/docs

### Step 9: Authenticate Using Swagger or Postman

Use /auth/signup to create a user

Use /auth/login to obtain an access token

In Swagger UI, click Authorize and enter username (email) and password

In Postman, use Authorization: Bearer <token>

### Step 10: Run Unit Tests

```bash
python -m pytest
```

### Step 11: Test APIs Using Postman

# Import the Postman collection from:

```bash
/postman/CurrencyExchange.postman_collection.json
```

Set the base_url variable

Run requests in the suggested order (Auth → Wallets → Currency → Transfer)

### Project Structure (High Level)

```
app/
├── api/ # API routes
├── core/ # DB and security setup
├── models/ # Database models
├── schemas/ # Request/response schemas
├── services/ # Business logic
├── tests/ # Unit/integration tests
└── main.py # Application entry point
```

### Notes: It is recommended to test the APIs using Swagger UI as Authorization is handled properly there. In Postman, you need to manually add the Authorization header with the Bearer token.
