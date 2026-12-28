# FinOps by raheel

Personal finance tracker built with Flask and PostgreSQL.

## Run with Docker Compose

1. Create your `.env` file:
   
   cp .env.example .env

   Then set POSTGRES_PASSWORD and SECRET_KEY to your own values.

2. Start the app and the database:
   
   docker compose up -d --build
   
3. Create the tables and the default categories (first run only):
   
   docker compose exec web flask --app run db upgrade
   docker compose exec web flask --app run seed
   
4. Open http://localhost:5000
