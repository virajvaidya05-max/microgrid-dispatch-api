# Microgrid Dispatch API

Allocate available battery energy across forecast demand slots, prioritizing higher electricity prices.

## How the service works

1. `server.py` receives HTTP requests. GET `/health` returns `{"status":"ok"}`. POST `/calculate` reads a JSON object and calls `calculate` from `model.py`.
2. The model reads required fields and uses `validation.number` to check numeric inputs. Values must be finite and meet the minimum. Booleans are rejected.
3. The handler returns the result as JSON. Invalid input, missing fields or malformed JSON return HTTP 400 with an `error` field. Unknown paths return HTTP 404. The request body must be 1–65,536 bytes.

## Files

| File | Purpose |
| --- | --- |
| `server.py` | Runs the local HTTP server and handles routes and JSON responses. |
| `model.py` | Contains the calculation independently of HTTP. |
| `validation.py` | Checks numeric types, finiteness and lower bounds. |
| `test_model.py` | Exercises the calculation using Python's unittest module. |

## Run locally

Use Python 3.10 or newer. No external packages are required.

```sh
python -m unittest -v
python server.py
```

The server listens at `http://127.0.0.1:8000`. Run requests in another terminal. Stop the server with Ctrl+C. Each project uses the same port, so run one at a time unless you change the port in `server.py`.

## Calculation

The model validates battery energy and each slot's demand and price as nonnegative numbers. It sorts slot indices by descending price, using the original index to break ties. For each slot it allocates the smaller of demand and remaining battery energy, then subtracts that allocation from the remaining energy.

| Input | Meaning |
| --- | --- |
| `battery_kwh` | Available stored energy in kWh. |
| `slots` | A list of 1–1000 objects. Each has `demand_kwh` and `price_per_kwh`. |

The response lists `battery_dispatch_kwh` in the original slot order, `remaining_kwh` after allocation and `estimated_savings` as the sum of allocated energy times each slot's price, rounded to four decimals.

## Worked example

```json
{"battery_kwh": 5, "slots": [{"demand_kwh": 4, "price_per_kwh": 0.2}, {"demand_kwh": 3, "price_per_kwh": 0.5}]}
```

The second slot receives 3 kWh first. The first slot receives the remaining 2 kWh. Estimated avoided cost is 3 × 0.5 + 2 × 0.2 = 1.9 in the price's currency.

```json
{"battery_dispatch_kwh": [2, 3], "remaining_kwh": 0, "estimated_savings": 1.9}
```

The model assumes the supplied energy is available at the start. It excludes charging costs, recharging, losses and power limits.

## Tests

`test_dispatch` checks the allocation in the example. `test_missing_input` checks that missing required fields raise a KeyError when calling the model.
