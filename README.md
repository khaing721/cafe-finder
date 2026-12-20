# Cafe Finder

## Project Overview
Cafe Finder is a web application developed using Python Flask.

The website helps users find cafes, explore menus,
and make demo reservations.

## Features
- Search cafes by name, location, or nearby station
- View cafe details
- Browse cafe menus
- Make demo bookings
- Receive booking confirmation
- Booking form validation

## Technologies
- Python
- Flask
- HTML
- CSS
- Jinja2

## Project Structure
- src/app.py: Main Flask application
- src/templates/: HTML templates
- src/static/: CSS styles
- docs/: Project documentation
- slides/: Presentation materials

## Installation

1. Install Python and Flask.

2. Navigate to the application folder:

```bash
cd src
```

3. Run the application:

```bash
flask --app app run
```

4. Open the local address displayed in the terminal.

## Limitations
This application currently provides demo bookings.
Reservations are not stored in a database.
## Overview
Cafe Finder is a Flask-based web application for browsing cafes, viewing cafe details, and submitting demo table bookings without a database.

## Runtime Environment
- Python: 3.12 (no database)
- Framework: Flask

## How to Run
```bash
cd src
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --host 0.0.0.0 --port 60300
### Quick Commit & Push in VS Code Terminal
```bash
cd ~/cafe-finder
git add README.md
git commit -m "https://drive.google.com/file/d/17k3z41l8NJj43F1FVaFDg3eBwoKoiuIJ/view?usp=drive_link"
git push origin main