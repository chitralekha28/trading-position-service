from fastapi import FastAPI

from position_service.models import OrderEvent
from position_service.position_manager import PositionManager
from fastapi import Depends

app = FastAPI()

position_manager = PositionManager()


def get_position_manager():
    return position_manager

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/events")
def receive_event(
    event: OrderEvent,
    manager: PositionManager = Depends(get_position_manager),
):
    accepted = manager.update(
        event.event_id,
        event.symbol,
        event.transaction_type,
        event.quantity,
    )

    if not accepted:
        return {"status": "duplicate"}

    return {"status": "accepted"}

@app.get("/position")
def get_position(
    manager: PositionManager = Depends(get_position_manager),
):
    return manager.get_positions()
def main():
    import argparse
    import uvicorn

    parser = argparse.ArgumentParser(
        description="Position Maintaining Service"
    )

    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host to bind the service to",
    )

    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to run the service on",
    )

    args = parser.parse_args()

    uvicorn.run(
        app,
        host=args.host,
        port=args.port,
    )


if __name__ == "__main__":
    main()