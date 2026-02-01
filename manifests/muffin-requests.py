import requests
import random
import string
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock

url = "http://muffin-wallet.ru"

wallets = []
wallets_lock = Lock()


def get_all_wallets():
    try:
        requests.get(f"{url}/v1/muffin-wallets", timeout=5)
    except Exception:
        pass


def get_wallet():
    with wallets_lock:
        if not wallets:
            return
        wallet_id = random.choice(wallets)
    try:
        requests.get(f"{url}/v1/muffin-wallets/{wallet_id}", timeout=5)
    except Exception:
        pass


def post_wallet():
    payload = {
        "type": random.choice(["CHOKOLATE", "CARAMEL", "PLAIN"]),
        "owner_name": "".join(random.choices(string.ascii_letters, k=20))
    }
    try:
        r = requests.post(f"{url}/v1/muffin-wallets", json=payload, timeout=5)
        if 200 <= r.status_code < 300:
            wallet_id = r.json()["id"]
            with wallets_lock:
                wallets.append(wallet_id)
    except Exception:
        pass


def post_transaction():
    with wallets_lock:
        if len(wallets) < 2:
            return
        from_id, to_id = random.sample(wallets, 2)
    payload = {
        "to_muffin_wallet_id": to_id,
        "amount": random.randint(0, 10)
    }
    try:
        requests.post(
            f"{url}/v1/muffin-wallet/{from_id}/transaction",
            json=payload,
            timeout=5
        )
    except Exception:
        pass


def worker(end_time):
    while time.time() < end_time:
        r = random.random()
        if r <= 0.25:
            post_wallet()
        elif r <= 0.5:
            get_all_wallets()
        elif r <= 0.75:
            get_wallet()
        else:
            post_transaction()


def main():
    end_time = time.time() + 600
    with ThreadPoolExecutor(max_workers=15) as executor:
        futures = [executor.submit(worker, end_time) for _ in range(15)]
        for _ in as_completed(futures):
            pass


if __name__ == "__main__":
    main()