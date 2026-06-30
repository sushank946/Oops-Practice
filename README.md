# Swigato

Simple e-commerce sample project demonstrating modular design for carts, orders, payments, and notifications.

## Overview

This repository contains a small service-oriented example app. Key modules:

- `model/` — domain models (`cart.py`, `item.py`, `order.py`, `user.py`).
- `service/` — business logic and orchestration (`cart_service.py`, `order_service.py`, `payment_service.py`, `notification_service.py`, `pricing_service.py`, `delivery_service.py`).
- `payment/` — payment implementations (`card_payment.py`, `upi_payment.py`, `payment_method.py`).
- `notification/` — notification senders (`email_notification.py`, `sms_notification.py`, `notification_sender`).
- `main.py` — entrypoint for running the app.

## Requirements

- Python 3.8+

Optional: create a virtual environment and install dependencies if you add any packages.

## Run

Run the application with:

```
python main.py
```

## Development

- Add dependencies to `requirements.txt` if needed.
- Run unit tests (if added) with your chosen test runner.

## Notes

This README is intentionally minimal. If you'd like, I can:

- Expand usage examples and CLI options.
- Add a `requirements.txt` or `pyproject.toml`.
- Include a sample configuration and run scripts.
