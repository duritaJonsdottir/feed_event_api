# GroAqua Feed Event API

A small REST API for recording, listing, updating, and deleting feed events.

## Stack

- Python 3.14.6
- FastAPI + Pydantic (validation, request/response models)
- Uvicorn (ASGI server)
- In-memory storage (no database)

## Running it

```bash
python -m venv .venv
.venv\Scripts\activate # source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API is served at `http://127.0.0.1:8000`. Interactive docs (Swagger UI) are at
`http://127.0.0.1:8000/docs`.

## Data model

A feed event has:

| Field       | Type     | Notes                                  |
|-------------|----------|-----------------------------------------|
| `id`        | UUID     | Server-generated, returned on creation |
| `cageId`    | string   | Which cage the feed went to            |
| `feedType`  | string   | e.g. `"2mm"`, `"4mm"`                  |
| `amountKg`  | float    | Must be > 0                            |
| `timestamp` | datetime | ISO 8601, e.g. `2026-07-07T08:30:00Z`  |

## Endpoints

### Create a feed event

```bash
curl -X POST http://127.0.0.1:8000/feed-events \
  -H "Content-Type: application/json" \
  -d '{
        "cageId": "cage-12",
        "feedType": "4mm",
        "amountKg": 12.5,
        "timestamp": "2026-07-07T08:30:00Z"
      }'
```

Returns `201 Created` with the stored event, including its generated `id`.

### List all feed events

```bash
curl http://127.0.0.1:8000/feed-events
```

### Update a feed event

```bash
curl -X PATCH http://127.0.0.1:8000/feed-events/<id> \
  -H "Content-Type: application/json" \
  -d '{"amountKg": 13.0}'
```

Partial update — only send the fields you want to change. Returns `404` if the `id`
doesn't exist.

### Delete a feed event

```bash
curl -X DELETE http://127.0.0.1:8000/feed-events/<id>
```

Returns `204 No Content` on success, `404` if the `id` doesn't exist.

### Validation example (rejecting bad input)

```bash
curl -X POST http://127.0.0.1:8000/feed-events \
  -H "Content-Type: application/json" \
  -d '{
        "cageId": "cage-12",
        "feedType": "4mm",
        "amountKg": -5,
        "timestamp": "2026-07-07T08:30:00Z"
      }'
```

Returns `422 Unprocessable Entity` with a message pointing at `amountKg`, since it must
be greater than 0. The same happens for a missing `cageId` or a malformed `timestamp`.


## What I skipped, and why

The assignment asked for at most one optional feature. I chose **input validation**
(rejecting negative `amountKg`, missing `cageId`, and malformed `timestamp` — all
handled via Pydantic's field constraints and typed fields, shown above). I picked
this over the alternatives because it's the one that felt most natural to implement, and it can be implemented without much extra code.


## Testing

No automated tests are included. I tested manually via the
`/docs` Swagger UI and curl, covering:

1. Create an event → confirm `201` and a generated `id` in the response.
2. List events → confirm the created event appears.
3. Update an event (`amountKg` only) → confirm only that field changed.
4. Delete an event → confirm `204`, then confirm a second delete on the same `id`
   returns `404`.
5. Update/delete a nonexistent `id` → confirm `404`.
6. Create with `amountKg: -5`, a missing `cageId`, and a malformed `timestamp` →
   confirm `422` in each case.

Given more time, I'd add a small test folder using `pytest` and FastAPI's `TestClient`, with
the store dependency (`get_store` in `app/dependencies.py`) overridden to a fresh
instance per test to avoid shared state between tests.

## Project structure

```
app/
├── main.py          # creates the FastAPI app, wires up the router
├── routes.py        # the 4 CRUD endpoints
├── schemas.py        # Pydantic request/response models
├── storage.py        # in-memory repository
└── dependencies.py   # provides the store to routes via Depends
```
