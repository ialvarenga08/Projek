import sys
import requests

if len(sys.argv) < 2:
    print("URL required")
    sys.exit(1)

url = sys.argv[1]
resp = requests.get(url)

print("Status:", resp.status_code)
print("Headers:", resp.headers)
print("Body length:", len(resp.text))

