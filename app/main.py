from fastapi import FastAPI, Depends, HTTPException, status
from app.database import Base, engine
from app.config import settings
from app import models, schemas
from app.database import get_session
from app.utils import get_hashed_password, verify_password, create_access_token, create_refresh_token
from app.auth import get_current_user
from sqlalchemy.orm import Session

app = FastAPI()

if settings.create_tables:
	Base.metadata.create_all(bind=engine)




@app.get("/")
def root():
	return {"message": "Welcome to MyCart Authentication API"}


@app.post("/register")
def register_user(user: schemas.UserCreate, session: Session = Depends(get_session)):
	existing_user = session.query(models.User).filter_by(email=user.email).first()
	if existing_user:
		raise HTTPException(status_code=400, detail="Email already registered")

	encrypted_password = get_hashed_password(user.password)
	new_user = models.User(username=user.username, email=user.email, password=encrypted_password)
	session.add(new_user)
	session.commit()
	session.refresh(new_user)
	return {"message": "user created successfully"}




@app.post('/login', response_model=schemas.TokenSchema)
def login(request: schemas.RequestDetails, db: Session = Depends(get_session)):
	user = db.query(models.User).filter(models.User.email == request.email).first()
	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password")

	if not verify_password(request.password, user.password):
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password")

	access_token = create_access_token(user.id)
	refresh_token = create_refresh_token(user.id)

	token_db = models.TokenTable(user_id=user.id, access_token=access_token, refresh_token=refresh_token, revoked=False)
	db.add(token_db)
	db.commit()
	db.refresh(token_db)

	return {
		"username": user.username,
		"email": user.email,
		"access_token": access_token,
		"refresh_token": refresh_token,
	}



@app.get('/getusers')
def getusers(current_user=Depends(get_current_user), session: Session = Depends(get_session)):
	users = session.query(models.User).all()
	return users




@app.post('/change-password')
def change_password(request: schemas.ChangePassword, db: Session = Depends(get_session)):
    user = db.query(models.User).filter(models.User.email == request.email).first()
    print(user)   #
    if user is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User not found")
    
    if not verify_password(request.old_password, user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid old password")
    
    encrypted_password = get_hashed_password(request.new_password)
    user.password = encrypted_password
    db.commit()
    
    return {"message": "Password changed successfully"}
