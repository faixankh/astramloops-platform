import requests

payload = {
    "customer_tenure": 18,
    "monthly_spend": 72.4,
    "support_tickets": 3,
    "contract_type": "annual",
    "region": "EU",
}
res = requests.post("http://127.0.0.1:8000/api/v1/predict", json=payload, headers={"x-api-key": "demo-mlops-key"})
print(res.json())
