import requests 

def check_url_(url):
    try:
        if not url.startswith(("http://","https://")):
            url = "http://"+url
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            return "The URL appears to be reachable and safe."
        elif 400 <= response.status_code <500:
            return f'Client error : {response.status_code} - {response.reason}'
        elif 500 == response.status_code < 600:
            return f'Server error : {response.status_code} - {response.reason}'
        else:
            return f'Other Status (Status: {response.status_code} - {response.reason})'
        
    except requests.exceptions.RequestException as e:
        return f"URL are not availble on the internet"
