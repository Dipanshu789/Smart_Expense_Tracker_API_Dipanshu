from fastapi import FastAPI

from .routes import router as expenses_router

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A production-ready REST API for managing personal expenses. Features robust validation and in-memory storage with JSON persistence.",
    version="1.0.0",
)

app.include_router(expenses_router)

@app.get("/", include_in_schema=False)
def root():
    return {"message": "Welcome to the Smart Expense Tracker API. Visit /docs for documentation."}
