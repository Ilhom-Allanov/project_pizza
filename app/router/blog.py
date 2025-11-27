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

@router.get("/blog", response_class=HTMLResponse)
async def blog(request: Request, page: int = 1, db: Session = Depends(get_db)):
    per_page = 6
    offset_value = (page - 1) * per_page
    products = db.query(Blog).offset(offset_value).limit(per_page).all()
    total = db.query(Blog).count()
    total_pages = (total + per_page - 1) // per_page
    # blog = db.query(Blog).all()
    return templates.TemplateResponse("blog.html", {
        "request": request,
        "products": products,
        "page": page,
        "total_pages": total_pages

    })


@router.get("/create_blog", response_class=HTMLResponse)
async def register_form(request: Request):
    return templates.TemplateResponse("create_blog.html",
                                      {"request": request})

@router.post("/create_blog")
async def create_register(request: Request):
    form = await request.form()

    title = form.get("title")
    text = form.get("text")
    image: UploadFile = form.get("image")


    file_path = os.path.join(UPLOAD_DIRECTION, image.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)


    blog = Blog(
        image=image.filename,
        title=title,
        text=text,
    )
    db.add(blog)
    db.commit()



    return RedirectResponse("/blog", status_code=HTTP_302_FOUND)


