from fastapi import FastAPI
from .routers import auth, media, resume

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Project server running correctly ✅"}

# include routers
app.include_router(auth.router)
app.include_router(media.router)
app.include_router(resume.router)

