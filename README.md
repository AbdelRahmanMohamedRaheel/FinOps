# FinOps by raheel

Personal finance tracker built with Flask and PostgreSQL.

## Run locally

1. Create a virtual environment and install dependencies:
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   

2. Start PostgreSQL in a container (choose your own password):
   docker run --name finops-db \
     -e POSTGRES_USER=finops \
     -e POSTGRES_PASSWORD=<your-password> \
     -e POSTGRES_DB=finops \
     -p 5432:5432 \
     -v finops_pgdata:/var/lib/postgresql/data \
     -d postgres:16

3. Copy `.env.example` to `.env` and set the same password in `DATABASE_URL`.

4. Create the tables and default categories:
   
   flask --app run db upgrade
   flask --app run seed
   
5. Run the app:
   python run.py
   