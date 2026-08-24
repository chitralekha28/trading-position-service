from order_service.main import process_csv


def test_invalid_row_does_not_stop_processing(tmp_path, monkeypatch):
    csv_file = tmp_path / "orders.csv"

    csv_file.write_text(
        "event_id,symbol,transaction_type,quantity\n"
        "evt-001,RELIANCE,BUY,100\n"
        "evt-002,TCS,HOLD,50\n"
        "evt-003,INFY,BUY,200\n",
        encoding="utf-8",
    )

    sent_events = []

    def fake_send_event(event, service_url):
        sent_events.append(event)
        return True

    monkeypatch.setattr(
        "order_service.main.send_event",
        fake_send_event,
    )

    process_csv(
        str(csv_file),
        "http://127.0.0.1:8000/events",
        max_events_per_second=1000,
    )

    assert [event.event_id for event in sent_events] == [
        "evt-001",
        "evt-003",
    ]