# Troubleshooting Log

## Case 1: /health returns 503 although the database is running

The app container ran fine, but /health returned 503 with "database": "down"

Root cause:DATABASE_URL used localhost. Inside a container localhost means the container itself, and there is no PostgreSQL in the app container.

Fix: Run the app and the database with Docker Compose so they share a network and use the database service name (db) as the host instead of localhost

How I verified: After the change /health returned 200 with "database": "up"