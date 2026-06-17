from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.oylan import send_message

 
app = FastAPI()
 
class ChatRequest(BaseModel):
    message: str
 
@app.get("/")
def root():
    return {"message": "Oylan assistant is running!"}

@app.get("/health")
def health():
    return {"status": "ok"}
 
@app.post("/chat")
async def chat(req: ChatRequest):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    try:
        reply = await send_message(req.message)
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


class PCConfigRequest(BaseModel):
    budget: int
    target_games: str
    current_specs: str


@app.get("/user/location")
def get_user_location():
    return {
        "city": "Almaty",
        "country": "Kazakhstan"
    }

@app.post("/assistant/pc_config")
def analyze_pc_config(req: PCConfigRequest):
    return {
        "status": "analyzed",
        "received_budget": req.budget,
        "games": req.target_games,
        "specs": req.current_specs,
        "ai_suggestion": "Oylan will analyze your requirements and suggest optimal PC components within your budget."
    }
