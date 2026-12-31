<<<<<<< HEAD
# Work Order Management API

A RESTful API built with FastAPI for managing work orders, featuring AI-powered work-order description summarization using Groq LLM.

## Features

- Create work orders with automatic ID generation.
- Retrieve all work orders.
- Retrieve individual work orders by ID.
- Update work-order status.
- Validate request data using Pydantic.
- Structured error handling.
- AI-powered work-order summarization using Groq API.
- Environment-based API key management.

## Technology Stack

- Python 3.14.10
- FastAPI
- Pydantic
- Groq API
- Groq Python SDK
- Uvicorn
- python-dotenv
- uv

## Project Structure

```text
work-order-tracker/
├── app/
   ├── __init__.py
   ├── main.py
   ├── models.py
   ├── schemas.py
   └── services.py
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SairajPatil04/work-order-tracker.git
cd work-order-tracker
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Obtain your API key from the Groq developer console.

### 4. Run the application

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/work-orders` | Create a work order |
| GET | `/work-orders` | Retrieve all work orders |
| GET | `/work-orders/{work_order_id}` | Retrieve a work order |
| PATCH | `/work-orders/{work_order_id}/status` | Update work-order status |
| POST | `/work-orders/{work_order_id}/summarize` | Generate an AI summary |

## Work Order Statuses

The API supports three statuses:

- `Open`
- `In Progress`
- `Completed`

## Error Handling

The API provides structured error responses for:

- Invalid request data (`422`)
- Work order not found (`404`)
- External Groq API failures (`502` / `503`)

## Storage

Work orders are currently stored in an in-memory Python dictionary. Data is not persistent and will be lost when the application restarts.

## License

This project is available for educational and demonstration purposes.
=======
# Work Order Management API

A RESTful API built with FastAPI for managing work orders, featuring AI-powered work-order description summarization using Groq LLM.

## Features

- Create work orders with automatic ID generation.
- Retrieve all work orders.
- Retrieve individual work orders by ID.
- Update work-order status.
- Validate request data using Pydantic.
- Structured error handling.
- AI-powered work-order summarization using Groq API.
- Environment-based API key management.

## Technology Stack

- Python 3.14.10
- FastAPI
- Pydantic
- Groq API
- Groq Python SDK
- Uvicorn
- python-dotenv
- uv

## Project Structure

```text
work-order-tracker/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── services.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd work-order-tracker
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Obtain your API key from the Groq developer console.

### 4. Run the application

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/work-orders` | Create a work order |
| GET | `/work-orders` | Retrieve all work orders |
| GET | `/work-orders/{work_order_id}` | Retrieve a work order |
| PATCH | `/work-orders/{work_order_id}/status` | Update work-order status |
| POST | `/work-orders/{work_order_id}/summarize` | Generate an AI summary |

## Work Order Statuses

The API supports three statuses:

- `Open`
- `In Progress`
- `Completed`

## Error Handling

The API provides structured error responses for:

- Invalid request data (`422`)
- Work order not found (`404`)
- External Groq API failures (`502` / `503`)

## Storage

Work orders are currently stored in an in-memory Python dictionary. Data is not persistent and will be lost when the application restarts.

## License

This project is available for educational and demonstration purposes.
>>>>>>> 9209dcf (Resturcturing .gitignore and README.md)
