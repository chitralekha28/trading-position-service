import csv
import logging
import time
import httpx

from order_service.validator import validate_row
from position_service.models import OrderEvent


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def send_event(
    event: OrderEvent,
    client: httpx.Client,
    service_url: str,
) -> bool:
    try:
        response = client.post(
            service_url,
            json=event.model_dump(),
        )

        response.raise_for_status()

        logger.info(
            "Successfully sent event %s",
            event.event_id,
        )

        return True

    except httpx.HTTPError as exc:
        logger.error(
            "Failed to send event %s: %s",
            event.event_id,
            exc,
        )
        return False


def process_csv(
    file_path: str,
    position_service_url: str,
    max_events_per_second: float = 50,
):
    delay = 1 / max_events_per_second
    seen_event_ids = set()

    with open(
        file_path,
        newline="",
        encoding="utf-8",
    ) as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):

            event, error = validate_row(row)

            if error:
                logger.warning(
                    "Rejected row %d: %s",
                    row_number,
                    error,
                )
                continue

            if event.event_id in seen_event_ids:
                logger.info(
                    "Ignoring duplicate event %s",
                    event.event_id,
                )
                continue

            seen_event_ids.add(event.event_id)

            logger.info(
                "Accepted event %s",
                event.event_id,
            )

            send_event(
                event,
                position_service_url,
            )

            time.sleep(delay)

    logger.info("Input processing complete")

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Order Update Service"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to order updates CSV file",
    )

    parser.add_argument(
        "--position-url",
        default="http://127.0.0.1:8000/events",
        help="Position Service event endpoint",
    )

    parser.add_argument(
        "--rate",
        type=float,
        default=50,
        help="Maximum events per second",
    )

    args = parser.parse_args()

    process_csv(
        file_path=args.file,
        position_service_url=args.position_url,
        max_events_per_second=args.rate,
    )