import uvicorn
from fastapi import FastAPI

from api.auth import router as auth_router
from api.roles import router as roles_router
from api.sensitive import router as sensitive_router


app = FastAPI()

app.include_router(auth_router)
app.include_router(roles_router)
app.include_router(sensitive_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)