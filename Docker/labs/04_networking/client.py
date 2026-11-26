import urllib.request

# "server" resolves via Docker's embedded DNS because both containers are on
# the same user-defined network and the server was named --name server.
URL = "http://server:8080"

with urllib.request.urlopen(URL, timeout=5) as resp:
    print(f"Client received: {resp.read().decode().strip()}")
