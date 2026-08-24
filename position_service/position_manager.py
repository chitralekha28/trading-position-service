import threading
class PositionManager:

    def __init__(self):
        self.positions = {}
        self.processed_event_ids = set()
        self.lock = threading.Lock()

    def update(self, event_id, symbol, transaction_type, quantity):
        with self.lock:
            if event_id in self.processed_event_ids:
                return False

            self.processed_event_ids.add(event_id)

            if symbol not in self.positions:
                self.positions[symbol] = 0

            if transaction_type == "BUY":
                self.positions[symbol] += quantity
            elif transaction_type == "SELL":
                self.positions[symbol] -= quantity

            return True

    def get_positions(self):
        with self.lock:
            return self.positions.copy()