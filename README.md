
# AI Ticket Triage (Perfect Submission)

## Run
docker-compose up --build

## Features
- Ticket classification
- Priority detection
- Custom rule: refund → Billing + P1
- SQLite DB
- Unit tests

## Design
- Controller: Flask routes
- Service: analyze()
- DB: SQLite simple schema

## Trade-offs
- Keyword-based NLP (fast, simple but limited)
- No ML model (as per constraints)

## Improvements
- Use ML model
- Better UI
- Advanced scoring

## Test
pytest backend/tests
