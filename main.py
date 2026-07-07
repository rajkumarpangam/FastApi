from fastapi import FastAPI
from pydantic import BaseModel
 
app = FastAPI()
 
applications = []
next_id = 1
 
class Application(BaseModel):
    company_name: str
    role: str
    status: str
 
@app.get("/applications")
def get_applications():
    return applications
 
@app.post("/applications")
def add_application(data: Application):
    global next_id
    new_app = {
        "id": next_id,
        "company_name": data.company_name,
        "role": data.role,
        "status": data.status
    }
    applications.append(new_app)
    next_id += 1
    return {"message": "Application added!"}
 
@app.put("/applications/{app_id}")
def update_status(app_id: int, data: Application):
    for app in applications:
        if app["id"] == app_id:
            app["status"] = data.status
            return {"message": "Status updated!"}
    return {"message": "Application not found"}
 
@app.delete("/applications/{app_id}")
def delete_application(app_id: int):
    for app in applications:
        if app["id"] == app_id:
            applications.remove(app)
            return {"message": "Application deleted!"}
    return {"message": "Application not found"}