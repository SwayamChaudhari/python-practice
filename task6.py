import requests
try:
    response = requests.get(url="https://api.github.com/users/octocat")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(data['name'])
        print(data['public_repos'])
        print(data['followers'])
    else:
        print(f"Request failed with status {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Error: {e}")

    