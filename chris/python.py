from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

# Fake user (for demo only)
FAKE_USER = {
    "username": "admin",
    "password": "1234"
}

@app.get("/", response_class=HTMLResponse)
def login_page():
    with open("index.html", "r") as file:
        return file.read()

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    if username == FAKE_USER["username"] and password == FAKE_USER["password"]:
        return {"status": "success", "message": "Login successful"}
    else:
        return {"status": "error", "message": "Invalid username or password"}

