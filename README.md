# Hostname IP & Geolocation Lookup

A simple Python CLI tool that resolves a hostname to its IP address and retrieves geolocation details (country, region, city, ISP, coordinates) using the [ip-api.com](http://ip-api.com) service.

## Features

- Resolves any hostname to its IPv4 address using Python's built-in `socket` module
- Fetches geolocation data (country, region, city, ISP, latitude, longitude) via a free public API
- Handles invalid hostnames and failed API lookups gracefully

## Requirements

- Python 3.7+
- `requests` library

Install dependencies:

```bash
pip install requests
```

## Usage

```bash
python geolocate.py
```

You'll be prompted to enter a hostname:

```
Enter a hostname to scan: github.com
IP address of github.com: 140.82.112.3
IP: 140.82.112.3
Country: United States
Region: California
City: San Francisco
ISP: GitHub, Inc.
Latitude: 37.7749
Longitude: -122.4194
```

## How It Works

1. `socket.gethostbyname()` resolves the given hostname to an IPv4 address.
2. The resolved IP is sent to `ip-api.com`'s JSON endpoint.
3. The returned data is parsed and printed in a readable format.

## Notes & Limitations

- Uses the **free tier** of ip-api.com, which is:
  - HTTP only (not HTTPS)
  - Rate-limited to 45 requests per minute
- Not intended for scanning large batches of hosts or production use
- Private/reserved IP ranges (e.g. `127.0.0.1`, `192.168.x.x`) will return a failed lookup, since they aren't publicly routable

## Disclaimer

This tool is intended for educational purposes and legitimate network diagnostics only. Always ensure you have permission before performing lookups on infrastructure you don't own or manage.

## License

MIT
