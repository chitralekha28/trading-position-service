# Trading Position Service

A small Python project with two services that process trading order updates and maintain the current position of each symbol.

## How it works

There are two services:

1. **Order Update Service**
   - Reads the CSV file row by row.
   - Validates each order.
   - Skips invalid rows.
   - Sends valid orders to the Position Service.
   - Processes events in CSV order.
   - Limits the sending rate to a maximum of 50 events per second.

2. **Position Service**
   - Receives orders through an HTTP API.
   - Maintains the current position for each symbol.
   - `BUY` increases the position.
   - `SELL` decreases the position.
   - Ignores duplicate event IDs.
   - Provides the current positions through `/position`.

### Flow

```text
order_updates.csv
       |
       v
Order Update Service
       |
       | HTTP
       v
Position Service
       |
       v
GET /position


##Why HTTP?

I used HTTP because it is simple, easy to test locally, and does not require any external infrastructure such as Redis or Kafka.

The Order Service sends events to:

POST /events

Example event:

{
  "event_id": "evt-0001",
  "symbol": "RELIANCE",
  "transaction_type": "BUY",
  "quantity": 90
}
Validation

An event is accepted only when:

event_id is not blank.
symbol is not blank.
transaction_type is BUY or SELL.
quantity is a positive integer.

Invalid rows are logged and skipped so that processing can continue with the next row.

For duplicate event IDs, the first valid event is processed and later events with the same ID are ignored.

Project Structure
trading-position-service/
│
├── order_service/
│   ├── main.py
│   └── validator.py
│
├── position_service/
│   ├── main.py
│   ├── models.py
│   └── position_manager.py
│
├── tests/
│   ├── test_api.py
│   ├── test_order_service.py
│   └── test_validator.py
│
├── data/
│   └── order_updates.csv
│
├── requirements.txt
└── README.md
Setup

Create a virtual environment:

python -m venv venv

On Windows:

venv\Scripts\activate

Install dependencies:

python -m pip install -r requirements.txt
Run the project

The two services need to run in separate terminals.

1. Start Position Service
python -m position_service.main

By default it runs on:

http://127.0.0.1:8000
2. Start Order Update Service

In another terminal:

python -m order_service.main --file data/order_updates.csv

The CSV path can be changed using --file.

The Position Service URL can also be changed:

python -m order_service.main --file data/order_updates.csv --position-url http://127.0.0.1:9000/events

The event rate can be configured using:

python -m order_service.main --file data/order_updates.csv --rate 50
API
Health
GET /health

Example response:

{
  "status": "ok"
}
Receive Event
POST /events

Example:

{
  "event_id": "evt-0001",
  "symbol": "RELIANCE",
  "transaction_type": "BUY",
  "quantity": 90
}
Get Positions
GET /position

Example response:

{
  "RELIANCE": 90,
  "TCS": -75
}

Zero and negative positions are valid.

Swagger API documentation is available at:

http://127.0.0.1:8000/docs
Testing

Run all tests using:

python -m pytest

The tests cover:

BUY and SELL calculations
Multiple symbols
Negative and zero positions
Duplicate event IDs
Invalid transaction types
Invalid quantities
Blank event IDs and symbols
Continuing after invalid CSV rows
API responses
CSV processing
Error Handling

Invalid CSV rows are logged with the reason and skipped.

If the Position Service cannot be reached, the Order Service logs the HTTP error.

Malformed input does not stop the complete CSV processing.

State

Positions and processed event IDs are stored in memory.

If the Position Service is restarted, the current positions and processed event IDs are lost.

Concurrency

A thread lock is used when accessing shared position data so that position updates and API reads remain safe when requests happen concurrently.

AI Assistance

AI-assisted tools were used during development for understanding requirements, debugging, test planning, and documentation.
