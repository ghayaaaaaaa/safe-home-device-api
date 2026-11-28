# Safe Home Device API

**Portfolio attribution:** Ghaya Fouad · **Implementation:** AI-assisted clean-room sample

A local Flask API for simulating a small set of home devices. It demonstrates a bounded command surface, strict JSON validation, predictable errors, and an application factory without connecting to hardware.

## Safety-focused design

- Accepts only `turn_on`, `turn_off`, and `status` commands.
- Rejects arbitrary command strings, unknown request fields, malformed JSON, and oversized request bodies.
- Keeps device state in memory; it uses no serial port, filesystem data store, or external network call.
- Binds the demo server to `127.0.0.1` with Flask debug mode disabled.
- Adds no wildcard CORS policy.

## Run locally

Use Python 3.11 or newer.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m safe_home_api
```

The local API listens at `http://127.0.0.1:5000`.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/health` | Basic liveness response |
| `GET` | `/devices` | List simulated devices |
| `GET` | `/devices/{device_id}` | Read one simulated device |
| `POST` | `/devices/{device_id}/commands` | Apply one allowlisted command |

Example command:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/devices/kitchen-light/commands -ContentType 'application/json' -Body '{"command":"turn_on"}'
```

An unsupported command returns a structured `400` response. An unknown device returns `404`.

## Scope and limitations

This is a local simulator, not a smart-home controller. It has no authentication, authorization, persistent storage, hardware integration, or production server configuration. Keep it on loopback; do not expose it to a network or use it to control real devices. Flask's built-in server is for local development, not production. No runtime or automated test result is claimed for this portfolio sample.

## Provenance

Presented under the name Ghaya Fouad. This AI-assisted clean rewrite is inspired by a smart-home Flask and serial API notebook supplied by Ghaya. The original notebook, hardware code, credentials, client identifiers, and data are not included. The sample simulates fictional devices and does not train a model. No open-source license is included.
