from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from typing import List
from .config import settings
from .db import init_db, log_interaction, get_recent
from .faq_data import FAQ_PAIRS
from .nlp import FAQMatcher
from .schemas import AskRequest, AskResponse, RecentItem
import os

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)

questions: List[str] = [q for q, _ in FAQ_PAIRS]
answers_map = {q: a for q, a in FAQ_PAIRS}
matcher = FAQMatcher(questions)

@app.on_event("startup")
def startup():
    init_db()

static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", include_in_schema=False)
def root():
    return FileResponse(os.path.join(static_dir, "index.html"))

@app.get("/health")
def health():
    return {"status": "ok", "version": settings.APP_VERSION}

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    user_msg = req.message.strip()
    if not user_msg:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    matched_q, score = matcher.best_match(user_msg)
    if score >= settings.LOG_THRESHOLD:
        bot_text = answers_map[matched_q]
        mq = matched_q
    else:
        bot_text = ("I’m not sure I understood. Could you rephrase? "
                    "Common topics: refund policy, shipping time, order status, contact support.")
        mq = ""
    log_interaction(user_msg, bot_text, mq, score)
    return AskResponse(response=bot_text, matched_question=mq, confidence=round(score, 3))

@app.get("/recent", response_model=List[RecentItem])
def recent(limit: int = 20):
    rows = get_recent(limit=limit)
    return [{"id": r[0], "user_text": r[1], "bot_text": r[2], "matched_question": r[3],
             "confidence": float(r[4]), "timestamp": r[5]} for r in rows]
