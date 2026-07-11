from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from config.database import SessionLocal
from controllers.UserController import create_user, make_encoded_string, read_file, write_file, letter_in_string, gpt_response
# from controllers.UserController import UserController
from models.User import User
import markdown

router = APIRouter()
views = Jinja2Templates(directory="views")


@router.get("/array-functions", response_class=HTMLResponse)
def array_functions(request: Request):
    return views.TemplateResponse(
        request=request,
        name="array_functions.html"
    )


@router.get("/array-functions", response_class=HTMLResponse)
def array_functions(request: Request):
    return views.TemplateResponse(
        request=request,
        name="array_functions.html"
    )

# def find

@router.get("/hasbi-gpt", response_class=HTMLResponse)
def hasbi_gpt_page(request: Request):
    chat_history = request.session.get("chat_history", [])
    return views.TemplateResponse(
        request=request,
        name="hasbi_gpt.html",
        context={"chat_history": chat_history}
    )

@router.post("/hasbi-gpt", response_class=HTMLResponse)
def handle_hasbi_gpt(request: Request, prompt: str = Form(...)):
    ai_response = gpt_response(prompt)
    html_response = markdown.markdown(ai_response.get("response", ""), extensions=['fenced_code', 'tables'])
    
    chat_history = request.session.get("chat_history", [])
    
    chat_history.append({"role": "user", "content": prompt})
    chat_history.append({"role": "ai", "content": html_response})
    
    request.session["chat_history"] = chat_history
    
    return views.TemplateResponse(
        request=request,
        name="hasbi_gpt.html",
        context={"chat_history": chat_history}
    )

@router.get("/hasbi-gpt/clear")
def clear_hasbi_gpt(request: Request):
    request.session.pop("chat_history", None)
    return RedirectResponse(url="/hasbi-gpt", status_code=303)


# to open a view to enter something and write in file 
@router.get("/write-in-file", response_class=HTMLResponse)
def write_in_file(request: Request):
    return views.TemplateResponse(
        request=request,
        name="write_in_file.html"
    )
@router.post("/write-in-file", response_class=HTMLResponse)
def write_in_file(request: Request, input_text: str = Form(...)):
    write_file(input_text)
    read_text = read_file()
    return views.TemplateResponse(
        request=request,
        name="write_in_file.html",
        context={"file_text": read_text}
    )

@router.get("/read-file", response_class=HTMLResponse)
async def read(request: Request):
    
    # write_file("Hasbi khan")
    file_text = read_file()
    return views.TemplateResponse(
        request=request,
        name="show_file.html",
        context={"message": file_text}
    )


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return views.TemplateResponse(
        request=request,
        name="add_user.html",
        context={"message": None}
    )


@router.get("/encoding", response_class=HTMLResponse)
async def encoding(request: Request):
    return views.TemplateResponse(
        request=request,
        name="encoding.html"
    )

@router.post("/encoding", response_class=HTMLResponse)
async def make_encode(request: Request, input_text: str = Form(...)):
    encoded_text = make_encoded_string(input_text)

    return views.TemplateResponse(
        request=request,
        name="encoding.html",
        context={"encoded_text": encoded_text}
    )


@router.get("/add-user", response_class=HTMLResponse)
async def add_user_page(request: Request):
    return views.TemplateResponse(
        request=request,
        name="add_user.html",
        context={"message": None}
    )


@router.post("/add-user", response_class=HTMLResponse)
async def store_user(request: Request, name: str = Form(...), email: str = Form(...), phone: str = Form(...)):
    db = SessionLocal()

    result = create_user(
        db,
        name,
        email,
        phone
    )

    db.close()

    return views.TemplateResponse(
        request=request,
        name="add_user.html",
        context={"message": result["message"]}
    )


@router.get("/all-users", response_class=HTMLResponse)
async def all_users(request: Request):
    db = SessionLocal()
    Users = db.query(User).all()
    db.close()

    return views.TemplateResponse(
        request=request,
        name="all_users.html",
        context={"users": Users}
    )