import urllib.request
import json

#SiddharthaRaj

def ip_info():
    ip = input("Enter the IP address, you want data for: ")
    url = f"http://ip-api.com/json/{ip}"

    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        req = urllib.request.Request(url, headers = headers)
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            if data["status"] == "success":
                print("IP information: ")
                print(f"IP: {data['query']}")
                print(f"Country: {data['country']}")
                print(f"Region: {data['regionName']}")
                print(f"City: {data['city']}")
                print(f"ISP: {data['isp']}")
                print(f"Timezone: {data['timezone']}")
                print(f"Latitude: {data['lat']}, Longitude: {data['lon']}")
            else:
                print(f"Error: {data.get('message', 'Unknown error')}")
    except Exception as e:
        print(f"Error fetching data: {e}")

if __name__ == "__main__":
    ip_info()
