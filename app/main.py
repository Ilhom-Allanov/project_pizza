
import os
from environs import Env
from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse, JSONResponse
from starlette.staticfiles import StaticFiles
from starlette.status import HTTP_302_FOUND
from app.router import create_contact, create_reg, blog, index, about, blog_single, menu, service

from app.bot import dp, bot, setup_webhook
env = Env()
env.read_env()

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")
UPLOAD_DIRECTION = "app/static/media"
os.makedirs(UPLOAD_DIRECTION, exist_ok=True)
app.mount("/static", StaticFiles(directory='app/static'), name="static")
app.include_router(create_contact.router)
app.include_router(create_reg.router)
app.include_router(blog.router)
app.include_router(blog_single.router)
app.include_router(index.router)
app.include_router(menu.router)
app.include_router(about.router)
app.include_router(service.router)





@app.post("/webhook")
async def telegram_webhook(request: Request):
    data = await request.json()
    await dp.feed_raw_update(bot, data)
    return JSONResponse({"ok": True})


@app.on_event("startup")
async def on_startup():
    await setup_webhook()