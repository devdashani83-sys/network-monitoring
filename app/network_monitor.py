
from urllib.parse import urlparse
import requests
import socket
import time


def check_website(url):
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        end_time = time.time()

        response_time = round((end_time - start_time) * 1000, 2)

        print(f"Website: {url}")
        print(f"HTTP Status: {response.status_code}")
        print(f"Response Time: {response_time} ms")

        if response.status_code < 400:
            print("Status: UP")
        else:
            print("Status: ERROR")

    except requests.exceptions.RequestException:
        print(f"Website: {url}")
        print("Status: DOWN")



def check_dns(domain):
    try:
        ip = socket.gethostbyname(domain)

        print(f"Domain: {domain}")
        print(f"IP Address: {ip}")
        print("DNS Status: SUCCESS")

        return True

    except socket.gaierror:
        print(f"Domain: {domain}")
        print("DNS Status: FAILED")

        return False

def check_port(host, port):
    try:
        connection = socket.create_connection((host, port), timeout=5)

        print(f"Host: {host}")
        print(f"Port: {port}")
        print("Status: REACHABLE")

        connection.close()

    except OSError:
        print(f"Host: {host}")
        print(f"Port: {port}")
        print("Status: NOT REACHABLE")

if __name__ == "__main__":
    print("===== NETWORK MONITOR =====")

    # Port checks
    servers = [
        ("google.com", 443),
        ("github.com", 443),
        ("google.com", 80)
    ]

    for host, port in servers:
        print("---------------------------")
        check_port(host, port)

    # Multiple website checks
    while True:
        try:
            count = int(input("How many websites do you want to monitor? "))

            if count > 0:
                break
            else:
                print("Please enter a number greater than 0!")

        except ValueError:
            print("Please enter a valid number!")

    websites = []

    for i in range(count):
        while True:
            website = input(f"Enter website {i + 1}: ")

            if website.startswith(("http://", "https://")):
                parsed_url = urlparse(website)

                if parsed_url.hostname:
                    websites.append(website)
                    break
                else:
                    print("Invalid website address! Hostname missing.")

            else:
                print("Invalid URL! Use http:// or https://")

    for website in websites:
        print("---------------------------")

        parsed_url = urlparse(website)
        domain = parsed_url.hostname

        dns_success = check_dns(domain)

        if dns_success:
            check_website(website)
        else:
            print("Skipping HTTP check because DNS failed.")