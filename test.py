import requests

# ERPNext API endpoint for asset details
base_url = 'http://localhost/api/resource/Asset/'

# Your API key
api_key = '1d3d99bd184fc39'

# Asset name or ID you want to fetch
asset_name = 'AL220813'

# Set up headers with API key
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json',
}

# Make the GET request
response = requests.get(f'{base_url}{asset_name}', headers=headers)

# Check if the request was successful (HTTP status code 200)
if response.status_code == 200:
    asset_data = response.json()
    print("Asset Details:")
    print(asset_data)
else:
    print(f"Failed to fetch asset details. Status code: {response.status_code}")
    print(response.text)
