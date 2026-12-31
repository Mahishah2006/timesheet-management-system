from fastapi import FastAPI

app = FastAPI(
    title="FastAPI User Service",
    description="User Service API for Timesheet Management System",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "User Service is running"}