# Development Log

## Date 4/12/2026 - 5/12/2026

### Completed
- Created the project with Git and a Python virtual environment, built the first
dashboard UI with Flask and Bootstrap.
- Ran PostgreSQL 16 in a Docker container (finops-db) with a persistent volume

### Notes
3mlt pull image gahza beta3t Postgres badal ma a install postgres w a3mel Dockerfile...El image template w el container nos5a shaghala menha



## Date 10/12/2026

### Completed
- Passwords and secret keys are kept in a private file (`.env`) that is never uploaded to Git so they  stay safe.
- Designed the database. It has 4 tables(users - categories - transactions - budgets)Two choices worth knowing:
- Passwords are stored scrambled (hashed), so even we can't read them.
- Money is stored in a format that doesn't make rounding mistakes.
- Restructured the app so it is built by a single function (`create_app()`). This makes it easy to run the same app in different places later: tests, Docker and Kubernetes.
- Created the actual tables in PostgreSQL using migrations. Think of a migration as a saved change history for the database, like Git but for tables.
- Added a command (`flask seed`) that creates the default categories: Food, Transport, Shopping and Bills. It is safe to run twice, because it never creates duplicates.
- Built register, login and logout pages. Logged-out visitors are sent to the login page, and only logged-in users can see the dashboard.
- Tested it: created an account, logged in, and checked that the database stores a scrambled password, not the real one.
- Saved everything to Git with the message `feat: add database models, migrations and seed command`

### Key Details
- `SECRET_KEY` signs the session cookie. Every replica must use the same value, otherwise users get logged out randomly. In Kubernetes it will come from a Secret.
- `migrations/` must be included in the Docker image, and `flask db upgrade` will run before the app starts (Init Container or Job).
- Flask must listen on `0.0.0.0` inside a container, or the port mapping will not reach it.




# Date 12/12/2026
### completed 