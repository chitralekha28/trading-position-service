from position_service.models import OrderEvent


def validate_row(row: dict) -> tuple[OrderEvent | None, str | None]:
    event_id = row.get("event_id")
    symbol = row.get("symbol")
    transaction_type = row.get("transaction_type")
    quantity = row.get("quantity")

    if event_id is None or not event_id.strip():
        return None, "event_id is blank"

    if symbol is None or not symbol.strip():
        return None, "symbol is blank"

    if transaction_type not in ("BUY", "SELL"):
        return None, f"invalid transaction_type: {transaction_type!r}"

    if quantity is None or not quantity.strip():
        return None, "quantity is blank"

    try:
        quantity_value = int(quantity)
    except ValueError:
        return None, f"quantity is not an integer: {quantity!r}"

    if quantity_value <= 0:
        return None, f"quantity must be positive: {quantity_value}"

    event = OrderEvent(
        event_id=event_id,
        symbol=symbol,
        transaction_type=transaction_type,
        quantity=quantity_value,
    )

    return event, None