import argparse
import json
import requests

def main():
    parser = argparse.ArgumentParser(description="Simple HTTP request tool")
    parser.add_argument("url", help="Target URL")
    parser.add_argument(
        "-X", "--method",
        choices=["GET", "POST"],
        default="GET",
        help="HTTP method to use (default: GET)",
    )
    parser.add_argument(
        "-d", "--data",
        help="Request body for POST (string or JSON)",
    )

    args = parser.parse_args()

    # Decide what to send for POST body
    json_body = None
    data_body = None

    if args.method == "POST" and args.data:
        # Try to interpret the data as JSON; if it fails, send raw text
        try:
            json_body = json.loads(args.data)
        except json.JSONDecodeError:
            data_body = args.data

    if args.method == "GET":
        resp = requests.get(args.url)
    else:  # POST
        resp = requests.post(args.url, json=json_body, data=data_body)

    print("Status:", resp.status_code)
    print("Headers:", dict(resp.headers))
    print("Body length:", len(resp.text))

if __name__ == "__main__":
    main()

