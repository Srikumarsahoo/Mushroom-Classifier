from fastapi import APIRouter
from fastapi.templating import Jinja2Templates
from fastapi import Request

router = APIRouter()

templates = Jinja2Templates(
    directory="frontend/templates"
)

@router.get("/")
async def home(
    request: Request
):

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "request": request
        }
    )
