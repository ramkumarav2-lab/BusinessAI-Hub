from app.schemas.auth import RegisterRequest

request = RegisterRequest(
    company_name="BusinessAI Hub",
    full_name="Ramkumar",
    email="ram@test.com",
    password="Password123"
)

print(request.model_dump())