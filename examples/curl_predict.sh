curl -X POST http://127.0.0.1:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"customer_tenure": 18, "monthly_spend": 72.4, "support_tickets": 3, "contract_type": "annual", "region": "EU"}'
