import os
import shutil
from fastapi import APIRouter, Depends
from fastapi import Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from starlette.responses import RedirectResponse
from starlette.status import HTTP_302_FOUND
from app.model import db, User2, Blog
from app.schemes import UserCreate, UserLogin
from app.send_from_gmail import send_gmail
import random
from sqlalchemy.orm import Session
from app.model import get_db

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")
UPLOAD_DIRECTION = "app/static/media"


@router.get("/blog-single", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("blog-single.html",
                                      {"request": request})

