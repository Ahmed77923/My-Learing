import os
import time

import redis

r = redis.Redis(host="redis", port=6379, decode_responses=True)

for attempt in range(10):
    try:
        r.ping()
        break
    except redis.exceptions.ConnectionError:
        time.sleep(1)

count = r.incr("hits")
print(f"This app has been 'hit' {count} time(s) (counter stored in the redis service).")
print(f"HOSTNAME env var inside this container: {os.environ.get('HOSTNAME')}")
