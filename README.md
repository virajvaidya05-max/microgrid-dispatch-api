# Microgrid Dispatch API

Allocate a charged battery across forecast demand periods, prioritizing the highest prices.

## Run

Requires Python 3.10 or newer. No external packages are needed.

```sh
python server.py
python -m unittest -v
```

Run tests before starting the server or in another terminal.

## Endpoints

- GET /health returns service status.
- POST /calculate accepts JSON and returns the dispatch allocation.
- Invalid inputs return HTTP 400.

Example request body

```json
{"battery_kwh": 5, "slots": [{"demand_kwh": 4, "price_per_kwh": 0.2}, {"demand_kwh": 3, "price_per_kwh": 0.5}]}
```

## Assumptions

The battery starts fully charged. The model excludes losses, recharging and charging costs. The server is a localhost demonstration. The calculation lives in model.py.
