# Fest Registration Portal — load-testing lab

A small FastAPI event-registration app, paired with Locust scenarios that put
it under load. The app is deliberately simple; the point of the repository is
the load profile, not the feature set.

## The app

FastAPI + Jinja2 templates over a SQLite database (`fest.db`).

| Route | Method | Purpose |
|---|---|---|
| `/register` | GET, POST | Create a user account |
| `/login` | GET, POST | Sign in |
| `/events` | GET | Browse the event catalogue |
| `/register_event/{event_id}` | GET | Register the signed-in user for an event |
| `/my-events` | GET | Events the current user has registered for |
| `/checkout` | GET | Checkout view |

`insert_events.py` seeds the catalogue; `database.py` holds the connection
helper and schema.

## The load tests

Four Locust scenarios, each targeting a different part of the system:

| File | Exercises |
|---|---|
| `locust/events_locustfile.py` | Read-heavy browsing of `/events` |
| `locust/checkout_locustfile.py` | Repeated hits on `/checkout` |
| `locust/myevents_locustfile.py` | Per-user `/my-events` lookups |
| `locust/locust/journey_locustfile.py` | A full browse → register → checkout journey |

Splitting them apart means a bottleneck can be attributed to one route rather
than inferred from a single blended run.

## Running it

```bash
pip install -r requirements.txt
python insert_events.py          # seed the event catalogue
uvicorn main:app --reload        # http://127.0.0.1:8000
```

Then point Locust at the running app:

```bash
locust -f locust/events_locustfile.py --host http://127.0.0.1:8000
```

Locust's web UI comes up on http://localhost:8089, where the user count and
spawn rate are set per run.
