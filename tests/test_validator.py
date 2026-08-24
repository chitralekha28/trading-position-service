from order_service.validator import validate_row


def test_valid_row():
    row = {
        "event_id": "evt-001",
        "symbol": "RELIANCE",
        "transaction_type": "BUY",
        "quantity": "100",
    }

    event, error = validate_row(row)

    assert error is None
    assert event is not None
    assert event.event_id == "evt-001"
    assert event.symbol == "RELIANCE"
    assert event.transaction_type == "BUY"
    assert event.quantity == 100
def test_invalid_transaction_type():
    row = {
        "event_id": "evt-002",
        "symbol": "TCS",
        "transaction_type": "HOLD",
        "quantity": "50",
    }

    event, error = validate_row(row)

    assert event is None
    assert "invalid transaction_type" in error

def test_zero_quantity():
    row = {
        "event_id": "evt-003",
        "symbol": "TCS",
        "transaction_type": "BUY",
        "quantity": "0",
    }

    event, error = validate_row(row)

    assert event is None
    assert "positive" in error

def test_negative_quantity():
    row = {
        "event_id": "evt-004",
        "symbol": "TCS",
        "transaction_type": "BUY",
        "quantity": "-10",
    }

    event, error = validate_row(row)

    assert event is None
    assert "positive" in error

def test_non_integer_quantity():
    row = {
        "event_id": "evt-005",
        "symbol": "TCS",
        "transaction_type": "BUY",
        "quantity": "10.5",
    }

    event, error = validate_row(row)

    assert event is None
    assert "not an integer" in error

def test_blank_quantity():
    row = {
        "event_id": "evt-006",
        "symbol": "TCS",
        "transaction_type": "BUY",
        "quantity": "",
    }

    event, error = validate_row(row)

    assert event is None
    assert error == "quantity is blank"

def test_blank_event_id():
    row = {
        "event_id": "",
        "symbol": "TCS",
        "transaction_type": "BUY",
        "quantity": "100",
    }

    event, error = validate_row(row)

    assert event is None
    assert error == "event_id is blank"
def test_blank_symbol():
    row = {
        "event_id": "evt-007",
        "symbol": "",
        "transaction_type": "BUY",
        "quantity": "100",
    }

    event, error = validate_row(row)

    assert event is None
    assert error == "symbol is blank"