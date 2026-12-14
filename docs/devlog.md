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
- Passwords and secret keys are kept in a private file (.env) that is never uploaded to Git so they  stay safe.
- Designed the database. It has 4 tables(users - categories - transactions - budgets)Two choices worth knowing:
- Passwords are stored scrambled (hashed), so even we can't read them.
- Money is stored in a format that doesn't make rounding mistakes.
- Restructured the app so it is built by a single function (create_app()). This makes it easy to run the same app in different places later: tests, Docker and Kubernetes.
- Created the actual tables in PostgreSQL using migrations. Think of a migration as a saved change history for the database, like Git but for tables.
- Added a command (flask seed) that creates the default categories: Food, Transport, Shopping and Bills. It is safe to run twice, because it never creates duplicates.
- Built register, login and logout pages. Logged-out visitors are sent to the login page, and only logged-in users can see the dashboard.
- Tested it: created an account, logged in, and checked that the database stores a scrambled password, not the real one.
- Saved everything to Git with the message feat: add database models, migrations and seed command

### Key Details
- SECRET_KEY signs the session cookie. Every replica must use the same value, otherwise users get logged out randomly. In Kubernetes it will come from a Secret.
- migrations/ must be included in the Docker image, and flask db upgrade will run before the app starts (Init Container or Job).
- Flask must listen on 0.0.0.0 inside a container, or the port mapping will not reach it.






# Date 12/12/2026
### completed 
- Finished the login system and tested it in the browser: registration, login and logout work, and the dashboard is only visible to logged-in users.

- Redesigned the sidebar to match the new design: narrow bar with icons only, and the active page highlighted.
  - Fixed it step by step: the style file wasn't created, then it wasn't linked in the page, then the page content was hidden under the bar.

- Added a health check page (/health). It tells us whether the app and the database are working.
  - Tested it by stopping the database on purpose: it reported "down", and went back to "ok" after starting the database again.

- Learned how to list every page the app knows about (flask --app run routes). It helps find out why a page shows "404 Not Found".

### Things to Remember
- The database container has to be started manually after restarting the computer, unless we set a restart policy.
- The health page checks the database, so it fits the "ready" check in Kubernetes. A separate lighter page will be needed for the "alive" check.

### Still Missing
- The add-transaction page is explained but not built yet.
- Tests and .env.example and the README




# Date 14/12/2026
- Built the "add transaction" feature. When a logged-in user fills the form (type, amount, date, description) and presses Save, the data is checked on the server and then stored in the database.
  - Every transaction is saved with the logged-in user's id, taken from the session and not from the form, so users can't add data to someone else's account.
  - Amounts are stored as exact decimal numbers, not floats, to avoid rounding mistakes with money.
- Connected the new feature to the app. The list of pages (flask --app run routes) now includes /transactions/add.
- Tested it: added a transaction from the page and confirmed the row exists in the database, using a command that runs psql inside the database container (docker exec).
- Prepared the project so another person can run it:
  - requirements.txt with the libraries.
  - .env.example with fake values, so people know which settings they need without seeing real passwords.
  - README.md with step-by-step instructions to run the project.


### Still Missing
- Tests (pytest) and the checks for the CI pipeline.
- Pushing the project to GitHub and inviting Ziad Nasser(Backend).
