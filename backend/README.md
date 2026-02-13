## Basic Setup
1. Import your individual router modules
from app.routers import users, projects, auth
2. Register (Include) the routers

You can add global prefixes or tags her as well
app.include_router(users.router)
app.include_router(projects.router)
app.include_router(auth.router)

TO RUN THE SERVER: uvicorn main:app --reload


# Best Practices
1. Manually add dependencies to requirements.txt, or create a separate file for each
- DONT do pip freeze > requirements.txt you'll get merge conflicts 
- Use pip command to get dependency version, then add to the requirements.txt file 
- Then do <dependency_name> == <version_number>

