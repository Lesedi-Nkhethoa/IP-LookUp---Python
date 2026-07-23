import socket 
import requests

def get_ip_address(hostname):
    try:
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    except socket.gaierror:
        return None

hostname = input("Enter a hostname to scan: ")
ip_address = get_ip_address(hostname)
if ip_address:
    print(f"IP address of {hostname}: {ip_address}")
else:
    print(f"Could not resolve hostname: {hostname}")

url = f"http://ip-api.com/json/{ip_address}"
response = requests.get(url)

data = response.json()

print("IP:", data["query"])
print("Country:", data["country"])
print("Region:", data["regionName"])
print("City:", data["city"])
print("ISP:", data["isp"])
print("Latitude:", data["lat"])
print("Longitude:", data["lon"])
