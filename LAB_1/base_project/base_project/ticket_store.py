from datetime import datetime
from typing import List, Dict, Any

from threading import Thread, Semaphore
import time

INITIAL_TIMESTAMP = datetime.now()

class CustomerThread(Thread):
    def __init__(self, customer: Dict[str, Any], store: "Store"):
        super().__init__(name=customer['name'])
        self.customer = customer
        self.store = store
    
    def run(self):
        time.sleep(self.customer['joinDelay'])

        if not self.customer['VIP']:
            self.store.vip_gate_sem.acquire()
            self.store.vip_gate_sem.release()

        self.store.store_sem.acquire()

        self.store.print_sem.acquire()
        print(f'{get_elapsed_seconds()}s: {self.name} (entering)')
        self.store.print_sem.release()

        time.sleep(self.customer['timeInStore'])

        self.store.earnings_sem.acquire()
        temp = self.store.total_earnings + self.customer['ticketCount'] * self.store.ticket_price
        self.store.total_earnings = temp
        self.store.earnings_sem.release()

        self.store.print_sem.acquire()
        print(f'{get_elapsed_seconds()}s: {self.name} (leaving)')
        self.store.print_sem.release()

        self.store.store_sem.release()

        if self.customer['VIP']:
            self.store.vips_sem.acquire()
            self.store.vips -= 1
            if self.store.vips == 0:
                self.store.vip_gate_sem.release()
            self.store.vips_sem.release()
        
class Store():
    def __init__(self, customers: List[Dict[str, Any]], ticket_price: float, max_occupancy: int, n_vips: int):
        self.customers = customers
        self.ticket_price = ticket_price
        self.max_occupancy = max_occupancy
        self.store_sem = Semaphore(max_occupancy)
        
        self.total_earnings = 0.0
        self.earnings_sem = Semaphore(1)

        self.print_sem = Semaphore(1)

        self.vips = n_vips
        self.vips_sem = Semaphore(1)
        self.vip_gate_sem = Semaphore(1 if n_vips == 0 else 0)

    def simulate(self):
        threads = []

        for customer in self.customers:
            customer_thread = CustomerThread(customer, self)
            customer_thread.start()
            threads.append(customer_thread)

        for thread in threads:
            thread.join()

        return self.total_earnings

def get_elapsed_seconds() -> float:
    return round((datetime.now() - INITIAL_TIMESTAMP).total_seconds(), 1)


def simulate_store(customers: List[Dict[str, Any]], ticket_price: float, max_occupancy: int, n_vips: int) -> float:
    store = Store(customers, ticket_price, max_occupancy, n_vips)

    return store.simulate()

