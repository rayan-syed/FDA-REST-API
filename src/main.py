from fastapi import FastAPI, HTTPException

app = FastAPI()

accounts = {}
notes = {}
next_account_id = 1
next_note_id = 1


@app.get("/")
def root():
    return {"message": "API is running"}


@app.post("/accounts")
def create_account(data: dict):
    global next_account_id

    username = data.get("username")

    if not username:
        raise HTTPException(
            status_code=400,
            detail="username is required")

    for account in accounts.values():
        if account["username"] == username:
            raise HTTPException(
                status_code=409,
                detail="username already exists")

    account = {
        "id": next_account_id,
        "username": username
    }
    accounts[next_account_id] = account
    notes[next_account_id] = []
    next_account_id += 1

    return account


@app.get("/accounts/{account_id}")
def get_account(account_id: int):
    if account_id not in accounts:
        raise HTTPException(
            status_code=404,
            detail="account not found")
    return accounts[account_id]


@app.post("/accounts/{account_id}/notes")
def add_note(account_id: int, data: dict):
    global next_note_id

    if account_id not in accounts:
        raise HTTPException(
            status_code=404,
            detail="account not found")

    text = data.get("text")
    if not text:
        raise HTTPException(
            status_code=400,
            detail="text is required")

    note = {
        "id": next_note_id,
        "text": text
    }
    notes[account_id].append(note)
    next_note_id += 1

    return note


@app.get("/accounts/{account_id}/notes")
def get_notes(account_id: int):
    if account_id not in accounts:
        raise HTTPException(
            status_code=404,
            detail="account not found")
    return notes[account_id]
