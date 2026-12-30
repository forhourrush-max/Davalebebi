import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import requests

URL = "https://jsonplaceholder.typicode.com/posts/{}"


def fetch_post(post_id):
    response = requests.get(URL.format(post_id), timeout=10)
    response.raise_for_status()
    return response.json()["title"]


def task_1():
    ids = range(1, 51)
    results = []

    start = time.perf_counter()
    expected = []
    for post_id in ids:
        expected.append(fetch_post(post_id))
    results.append(("თანმიმდევრული", time.perf_counter() - start))

    for workers in (1, 5, 10, 25):
        start = time.perf_counter()
        with ThreadPoolExecutor(max_workers=workers) as executor:
            titles = list(executor.map(fetch_post, ids))
        results.append((f"ThreadPool, workers={workers}", time.perf_counter() - start))
        assert titles == expected

    print(f"{'ვარიანტი':<28}{'დრო (წმ)':>10}")
    for name, duration in results:
        print(f"{name:<28}{duration:>10.2f}")


class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        current = self.balance
        time.sleep(0.0001)
        self.balance = current + amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("ანგარიშზე არ არის საკმარისი თანხა")
        current = self.balance
        time.sleep(0.0001)
        self.balance = current - amount


class SafeBankAccount(BankAccount):
    def __init__(self, balance=0):
        super().__init__(balance)
        self._lock = threading.Lock()

    def deposit(self, amount):
        with self._lock:
            super().deposit(amount)

    def withdraw(self, amount):
        with self._lock:
            super().withdraw(amount)


def repeat(operation, amount, times):
    for _ in range(times):
        operation(amount)


def run_threads(operations):
    threads = [
        threading.Thread(target=repeat, args=(operation, 10, 100))
        for operation in operations
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


def task_2():
    expected = 10 * 100 * 10

    account = BankAccount()
    run_threads([account.deposit] * 10)
    print(f"Lock-ის გარეშე: მოსალოდნელი {expected}, მივიღეთ {account.balance}")

    account = SafeBankAccount()
    run_threads([account.deposit] * 10)
    print(f"Lock-ით:        მოსალოდნელი {expected}, მივიღეთ {account.balance}")

    account = SafeBankAccount(5000)
    run_threads([account.deposit] * 5 + [account.withdraw] * 5)
    print(f"შეტანა + გატანა: საბოლოო ბალანსი {account.balance}")


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def count_primes(start, end):
    return sum(1 for n in range(start, end) if is_prime(n))


def task_3():
    ranges = [(i, i + 500_000) for i in range(0, 2_000_000, 500_000)]
    starts, ends = zip(*ranges)
    results = []

    start_time = time.perf_counter()
    total = 0
    for start, end in ranges:
        total += count_primes(start, end)
    results.append(("თანმიმდევრული", time.perf_counter() - start_time, total))

    for name, executor_class in (
        ("Threads (4)", ThreadPoolExecutor),
        ("Processes (4)", ProcessPoolExecutor),
    ):
        start_time = time.perf_counter()
        with executor_class(max_workers=4) as executor:
            total = sum(executor.map(count_primes, starts, ends))
        results.append((name, time.perf_counter() - start_time, total))

    print(f"{'ვარიანტი':<20}{'დრო (წმ)':>10}{'მარტივი რიცხვები':>20}")
    for name, duration, total in results:
        print(f"{name:<20}{duration:>10.2f}{total:>20}")


if __name__ == "__main__":
    task_1()
    print()
    task_2()
    print()
    task_3()