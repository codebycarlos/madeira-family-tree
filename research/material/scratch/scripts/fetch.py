#!/usr/bin/env python3
"""Shared polite GET: ./fetch.py URL [outfile]. About 2.5 requests a second per host across all agents, cached."""
import fcntl, hashlib, os, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.path.dirname(HERE), "cache")
os.makedirs(CACHE, exist_ok=True)


def fetch(url):
    key = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest())
    if os.path.exists(key):
        with open(key, "rb") as f:
            return f.read()
    host = urllib.parse.urlparse(url).netloc
    if "familysearch" in host:
        sys.exit("FamilySearch is off limits to scripts")
    with open(os.path.join(CACHE, host + ".lock"), "a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        lock.seek(0)
        stamp = lock.read().strip()
        if stamp == "blocked":
            sys.exit(f"{host} has refused requests; stop using it")
        last, _, gap = (stamp or "0").partition(" ")
        gap = float(gap or 0.4)
        time.sleep(max(0, float(last) + gap - time.time()))
        state = None
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "family-history-research"})
            body = urllib.request.urlopen(req, timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 403:
                state = "blocked"
            elif e.code == 429:
                state = f"{time.time() + 60} 1.0"
            sys.exit(f"HTTP {e.code} {url}")
        finally:
            lock.seek(0)
            lock.truncate()
            lock.write(state or f"{time.time()} {gap}")
    with open(key, "wb") as f:
        f.write(body)
    return body


if __name__ == "__main__":
    data = fetch(sys.argv[1])
    if len(sys.argv) > 2:
        with open(sys.argv[2], "wb") as f:
            f.write(data)
    else:
        sys.stdout.buffer.write(data)
