import requests
import argparse

def dns_lookup(domain, record_type):
    url = "https://dns.google/resolve"
    params = {
        "name" : domain,
        "type" : record_type
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

    except requests.RequestException as error:
        print(f"Request error: {error}")
        return

    if data.get("Status") != 0:
       print("DNS query failed.")
       return

    answers = data.get("Answer", [])

    if not answers:
       print("No records found.")
       return

    for answer in answers:
        print(answer["data"])


if __name__ == "__main__":
   parser = argparse.ArgumentParser(
        description="DNS record lookup tool"
    )

   parser.add_argument("domain", help="Domain name")
   parser.add_argument(
        "record_type",
        choices=["A", "AAAA", "MX", "TXT", "CNAME"],
        help="DNS record type"
    )

   args = parser.parse_args()

   dns_lookup(args.domain, args.record_type)
