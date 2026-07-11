from sqlalchemy.orm import Session
from models.User import User
from google import genai

# class UserController:

def letter_in_string(text:str, letter:str) -> str:
    if letter in text:
        return letter
    else:
        return f"{letter} is not in {text}"

def read_file() -> str:

    raw = open("text.txt", "r")
    content = raw.read()
    raw.close()
    return content

def write_file(content: str):

    raw = open("text.txt", "w")
    raw.write(content)
    raw.close()
    # return content

def gpt_response(prompt: str):

    import os
    from dotenv import load_dotenv
    load_dotenv()
    googleaistudio_api_key = os.getenv("GEMINI_API_KEY")

    # Create Gemini client
    client = genai.Client(api_key=googleaistudio_api_key)

    # Generate a response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    responses = []
    responses.append(response.text)
    response_text = f"""{response.text}"""
    # return response_text
    return {
        "success": True,
        "response": response_text,
        "responses": responses
    }

def make_encoded_string(text: str) -> str:
    # encoded_array = []
    # for str in text:
    #     encoded_array.append(str)

    encoded = text.encode("utf-8")
    return encoded.hex()

def create_user(db: Session, name: str, email: str, phone: str):
    try:
        user = User(name=name, email=email, phone=phone)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {
            "success": True,
            "message": "User inserted successfully"
        }
    except Exception as e:
        db.rollback()
        return {
            "success": False,
            "message": f"Failed to insert user: {e}"
        }
    finally:
        db.close()
