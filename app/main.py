from fastapi import FastAPI
from .schemas import ModerationRequest, ModerationResult
from .classifier import classify_text

app = FastAPI(
    title="Content Moderation LLM API",
    description="LLM-powered moderation service using GPT-4.1-mini"
)

@app.post("/moderate", response_model=ModerationResult)
def moderate(req: ModerationRequest):
    return classify_text(req.text)


@app.get("/")
def health():
    return {"status": "ok"}
