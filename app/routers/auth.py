from fastapi import APIRouter , Depends , HTTPException , status 
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate , UserResponse
from app.services.auth_service import create_user , authenticate_user
from app.core.security import create_access_token
from app.core.dependencies import get_db
from app.models.user import User

router = APIRouter(prefix = "/auth", tags=["Auth"])
@router.post("/register",response_model = UserResponse)
def register(user_data:UserCreate , db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail = "Email already registered"
        )
    
    user = create_user(db,user_data.email,user_data.password)
    return user

@router.post("/login")
def login(user_data:UserCreate , db:Session=Depends(get_db)):
    user = authenticate_user(db,user_data.email , user_data.password)

    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED , 
            detail = "Invalid credentials",
        )
    
    token = create_access_token({"sub":str(user.id)})
    return {"access_token":token , "token_type":"bearer"}