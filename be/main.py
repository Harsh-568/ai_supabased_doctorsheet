from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

# ---------------- MODELS ---------------- #

class RegisterModel(BaseModel):
    name: str
    email: str
    password: str
    role: str
    specialization: str | None = None
    age: int | None = None


class LoginModel(BaseModel):
    email: str
    password: str


class AssignModel(BaseModel):
    doctor_id: str
    patient_id: str


# ---------------- REGISTER ---------------- #

@app.post("/register")
def register(user: RegisterModel):

    existing = supabase.table("users") \
        .select("*") \
        .eq("email", user.email) \
        .execute()

    if existing.data:
        return {"success": False, "message": "Email already exists"}

    response = supabase.table("users").insert({
        "name": user.name,
        "email": user.email,
        "password": user.password,
        "role": user.role,

        "specialization": user.specialization,
        "age": user.age
    }).execute()

    return {"success": True, "data": response.data}


# ---------------- LOGIN ---------------- #

@app.post("/login")
def login(user: LoginModel):

    result = supabase.table("users") \
        .select("*") \
        .eq("email", user.email) \
        .eq("password", user.password) \
        .execute()

    if result.data:
        return {"success": True, "user": result.data[0]}

    return {"success": False, "message": "Invalid credentials"}


# ---------------- ASSIGN DOCTOR ---------------- #

@app.post("/assign")
def assign(data: AssignModel):

    # assign doctor to patient (update patient row)
    response = supabase.table("users") \
        .update({"doctor_id": data.doctor_id}) \
        .eq("id", data.patient_id) \
        .eq("role", "patient") \
        .execute()

    return {"success": True, "data": response.data}


# ---------------- GET USERS ---------------- #

@app.get("/users")
def get_users():

    data = supabase.table("users").select("*").execute()

    return {"success": True, "data": data.data}