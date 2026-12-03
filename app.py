cat > ~/wazuh-soc-chatbot/app.py <<'PY'
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from indexer_client import get_alerts
from openrouter_client import analyze_alerts
app = FastAPI(
 title="Wazuh SOC Chatbot",
 version="1.0.0"
)
class ChatRequest(BaseModel):
 question: str
def detect_query_type(question: str):
 q = question.lower()
 categories = {
 "malware": [
 "malware", "malicious", "virus", "ransomware",
 "trojan", "backdoor", "infected",
 "malicious file", "suspicious file"
 ],
 "authentication": [
 "login", "logon", "authentication",
 "failed login", "failed authentication",
 "password", "brute force", "unauthorized login"
 ],
 "privilege": [
 "privilege", "privilege escalation", "root",
 "sudo", "administrator", "admin access", "elevated"
 ],
 "network": [
 "network", "port scan", "scan", "connection",
 "ip address", "firewall", "traffic"
 ],
 "windows": [
 "windows", "event id", "powershell",
 "powershell.exe", "cmd.exe", "registry"
 ]
 }
 for category, words in categories.items():
 for word in words:
 if word in q:
 return category, word
 return "general", None
@app.get("/")
def home():
 return {
 "message": "Wazuh SOC Chatbot is running",
 "ui": "/ui",
 "docs": "/docs"
 }
@app.get("/ui")
def ui():
 return FileResponse("static/index.html")
@app.get("/alerts")
def alerts(size: int = 10):
 try:
 data = get_alerts(size)
 return {"count": len(data), "alerts": data}
 except Exception as exc:
 raise HTTPException(
 status_code=502,
 detail="Unable to retrieve Wazuh alerts"
 ) from exc
@app.get("/analyze")
def analyze(size: int = 5):
 try:
 data = get_alerts(size)
 result = analyze_alerts(data)
 return {
 "count": len(data),
 "analysis": result
 }
 except Exception as exc:
 raise HTTPException(
 status_code=502,
 detail="Alert analysis failed"
 ) from exc
@app.post("/chat")
def chat(request: ChatRequest):
 question = request.question.strip()
 if not question:
 raise HTTPException(
 status_code=400,
 detail="Question cannot be empty"
 )
 query_type, keyword = detect_query_type(question)
 try:
 if keyword:
 data = get_alerts(
 size=10,
 keyword=keyword
 )
 else:
 data = get_alerts(size=10)
 answer = analyze_alerts(
 data,
 question=question
 )
 return {
Wazuh SOC Chatbot — Complete Configuration + Commands Page 8
 "question": question,
 "query_type": query_type,
 "keyword": keyword,
 "alert_count": len(data),
 "answer": answer
 }
 except Exception as exc:
 raise HTTPException(
 status_code=502,
 detail="Chat request failed"
 ) from exc
PY
