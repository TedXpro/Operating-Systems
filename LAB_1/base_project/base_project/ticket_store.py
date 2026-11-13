from datetime import datetime
from typing import List, Dict, Any


INITIAL_TIMESTAMP = datetime.now()


def get_elapsed_seconds() -> float:
    return round((datetime.now() - INITIAL_TIMESTAMP).total_seconds(), 1)


def simulate_store(customers: List[Dict[str, Any]], ticket_price: float, max_occupancy: int, n_vips: int) -> float:
    return 0.0
