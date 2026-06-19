# FastAPI Authentication Practice

A simple authentication system built with FastAPI while learning from the official documentation.

## What it does
- User registration with password hashing
- Login with JWT token
- Protected routes using OAuth2 password flow
- SQLite database with SQLModel

## Tech Stack
- FastAPI
- SQLModel
- PyJWT
- pwdlib

## How to run

1. Clone the repo
git clone https://github.com/ashish-io/FastApi-authentication.git

2. Create a virtual environment
python -m venv myenv
source myenv/bin/activate  # on windows: myenv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Create a .env file
SECRET_KEY=your_secret_key_here

5. Run the app
uvicorn main:app --reload

## API Endpoints
- POST /register - Register a new user
- POST /login - Login and get a token
- GET /user/me - Get current logged in user (protected)
- GET /user - Get all users (protected)