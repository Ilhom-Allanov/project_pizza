import os
import shutil
from fastapi import APIRouter
from fastapi import Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse
from starlette.status import HTTP_302_FOUND
from app.model import db, User

from app.bot import bot, CHAT_ID
router = APIRouter()
templates = Jinja2Templates(directory="app/templates")
UPLOAD_DIRECTION = "app/static/media"


@router.get("/contact", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("contact.html",
                                      {"request": request})


@router.post("/contact")
async def create_user(request: Request):
    form = await request.form()

    name = form.get("name")
    email = form.get("email")
    subject = form.get("subject")
    text = form.get("text")

    user = User(name=name,
         email=email,
         subject=subject,
         text=text)

    db.add(user)
    db.commit()

    if CHAT_ID:
        text = (
                    "<b>Yangi kontakt xabari</b>\n"
                    f"📱 <b>Name:</b> {name}\n"
                    f"✉️ <b>Email:</b> {email}\n"
                    f"🧾 <b>Subject:</b> {subject}\n"
                    f"📝 <b>Message:</b>{text}\n"
                )
        try:
            await bot.send_message(
                chat_id=CHAT_ID,
                text=text,
                parse_mode="HTML",
                disable_web_page_preview=True
            )
        except Exception:
            pass

        return RedirectResponse("/", status_code=HTTP_302_FOUND)
