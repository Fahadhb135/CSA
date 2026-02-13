from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 1. Import your individual router modules
# from app.routers import users, projects, auth
# 2. Register (Include) the routers
# You can add global prefixes or tags her as well
# app.include_router(users.router)
# app.include_router(projects.router)
# app.include_router(auth.router)



## TO RUN THE SERVER: uvicorn main:app --reload
# --- CORS Middleware Configuration ---
# This allows any origin, method, and header. 
# Perfect for hackathons; narrow this down for production!
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, PUT, etc.)
    allow_headers=["*"],  # Allows all headers
)


