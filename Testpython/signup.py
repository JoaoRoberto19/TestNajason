import requests

SUPABASE_URL = "https://mynxlubykylncinttggu.supabase.co"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im15bnhsdWJ5a3lsbmNpbnR0Z2d1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjUxODg2NzAsImV4cCI6MjA4MDc2NDY3MH0.Z-zqiD6_tjnF2WLU167z7jT5NzZaG72dWH0dpQW1N-Y"

url = f"{SUPABASE_URL}/auth/v1/signup" 

headers = {
    "apikey": API_KEY,
    "Content-Type": "application/json"
    "Authorization: Bearer <ACCES_TOKEN>"
}

data = {
    "email": "mouravieiraj@gmail.com",
    "password": "JoaoRoberto0503*"
}

response = requests.post(url, json=data, headers=headers)

print(response.json()) 

url = f"{SUPABASE_URL}/auth/v1/token?grant_type=password"

data = {
    "email": "mouravieiraj@gmail.com",
    "password": "Joao05032004"
}

response = requests.post(url, json=data, headers=headers)

resultado = response.json()

print(resultado)

token = resultado.get("access_token")
print("TOKEN:", token)