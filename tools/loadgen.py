"""Simple load generator. Usage: python loadgen.py URL SECONDS THREADS
Example: python loadgen.py http://localhost:8080/summary 40 24"""
import sys, threading, time, urllib.request

url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080/summary"
secs = int(sys.argv[2]) if len(sys.argv) > 2 else 40
threads = int(sys.argv[3]) if len(sys.argv) > 3 else 24
done = [0, 0]                       # ok, errors
lock = threading.Lock()
stop = time.time() + secs


def worker():
    while time.time() < stop:
        try:
            urllib.request.urlopen(url, timeout=10).read()
            with lock:
                done[0] += 1
        except Exception:
            with lock:
                done[1] += 1


for _ in range(threads):
    threading.Thread(target=worker, daemon=True).start()
last = 0
while time.time() < stop:
    time.sleep(5)
    print(f"{int(stop - time.time()):>3}s left | ok={done[0]} "
          f"errors={done[1]} | {(done[0] - last) // 5} req/s")
    last = done[0]
print("finished:", done[0], "requests,", done[1], "errors")
