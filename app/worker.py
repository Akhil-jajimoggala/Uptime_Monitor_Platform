import os
import time

from checker import check_url
from db import get_connection, init_db

INTERVAL = int(os.getenv("CHECK_INTERVAL_SECONDS", "60"))


def get_monitors():
    with get_connection() as conn:
        return conn.execute("SELECT id, url FROM monitors").fetchall()


def save_check(monitor_id, is_up, result, seconds):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO checks (monitor_id, is_up, result, response_time) VALUES (%s, %s, %s, %s)",
            (monitor_id, is_up, str(result), seconds)
        )


def run_once():
    for monitor_id, url in get_monitors():
        monitors = get_monitors()
        print(f"Checking {len(monitors)} monitors")
        is_up, result, seconds = check_url(url)
        try:
            save_check(monitor_id, is_up, result, seconds)
        except Exception as e:
            print(f"Error saving check for monitor {monitor_id}: {e}")
            continue    
        print(f"Monitor {monitor_id} ({url}): {is_up}, {result}, {seconds}")


def main():
    init_db()
    while True:
        try:
            run_once()
        except Exception as e:
            print(f"Error occurred while running checks: {e}")
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()