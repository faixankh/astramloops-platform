# Model Card: Customer Churn Risk v1

## Intended use
Predict customer churn risk for demonstration of the MLOps lifecycle.

## Inputs
- customer_tenure
- monthly_spend
- support_tickets
- contract_type
- region

## Governance
The model must pass validation, registry, drift, and canary gates before production promotion.

## Limitations
Synthetic demo data is used. This artifact demonstrates engineering workflow rather than a production business model trained on private customer data.
