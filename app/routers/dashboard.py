from fastapi import APIRouter, Depends, Request, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session
from app.database import get_session
from app.models import User

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

async def get_current_user(request: Request, session: Session = Depends(get_session)):
    user_id = request.cookies.get("user_id")
    if not user_id:
        return None
    user = session.get(User, int(user_id))
    return user

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(
    request: Request,
    user: User = Depends(get_current_user)
):
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)
    
    return templates.TemplateResponse("dashboard.html", {"request": request, "user": user})
