# URL Shortener

A simple URL shortener built with Django. Enter a long URL and get back a
short 5-character link that redirects to the original.

## How it works

- Submit a URL on the home page.
- The app generates a random 5-character code (letters and digits) and
  stores the pair in the database. If the URL was already shortened, the
  existing code is reused.
- Visiting `http://127.0.0.1:8000/<code>/` redirects to the original URL.

## Tech stack

- Python 3.12
- Django
- SQLite
- Pipenv
