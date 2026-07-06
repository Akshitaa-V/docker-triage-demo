# Docker Compose Two-Service Demo — Triage Service + Webhook Receiver

Two independent Python/Flask microservices, each in its own container, communicating
over Docker's internal network by service name (not localhost).

## Run

```bash
docker compose up --build
```

## Verify — urgent ticket (should escalate to webhook_receiver)

```bash
curl -X POST http://localhost:5000/triage -H "Content-Type: application/json" -d '{"text": "This is urgent, server down"}'
```

Check the webhook receiver logged it:

```bash
docker compose exec webhook_receiver cat webhook_log.jsonl
```

## Verify — normal ticket (should NOT escalate)

```bash
curl -X POST http://localhost:5000/triage -H "Content-Type: application/json" -d '{"text": "General question about billing"}'
```

## Health checks

```bash
curl http://localhost:5000/health
curl http://localhost:5001/health
```
