cat > ~/wazuh-soc-chatbot/openrouter_client.py <<'PY'
import os
import requests
from dotenv import load_dotenv
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
SYSTEM_PROMPT = """
You are an experienced SOC analyst assisting with Wazuh alerts.
Use only the supplied evidence.
Separate confirmed facts from hypotheses.
Do not claim a breach is confirmed without evidence.
Do not invent IP addresses, users, filenames, malware names,
timestamps, commands, or other events.
Explain:
Wazuh SOC Chatbot — Complete Configuration + Commands Page 5
1. What happened
2. Evidence
3. Security risk
4. Recommended investigation
5. SOC assessment
The model is advisory and must not execute commands or
trigger response actions.
"""
def analyze_alerts(alerts, question=None):
 if not OPENROUTER_API_KEY:
 raise RuntimeError("OPENROUTER_API_KEY is missing")
 if not OPENROUTER_MODEL:
 raise RuntimeError("OPENROUTER_MODEL is missing")
 if not alerts:
 return "No matching Wazuh alerts were found."
 alert_text = ""
 for i, alert in enumerate(alerts, 1):
 rule = alert.get("rule", {})
 agent = alert.get("agent", {})
 alert_text += f"""
ALERT {i}
Timestamp: {alert.get("timestamp")}
Agent: {agent.get("name")}
Agent IP: {agent.get("ip")}
Rule ID: {rule.get("id")}
Rule Level: {rule.get("level")}
Rule Description: {rule.get("description")}
Location: {alert.get("location")}
Full Log: {alert.get("full_log")}
Data: {alert.get("data")}
----------------------------------------
"""
 question_text = (
 question if question
 else "Analyze the supplied Wazuh alerts."
 )
 prompt = f"""
SOC analyst question:
{question_text}
Wazuh alert evidence:
{alert_text}
Answer using:
### Answer
### Evidence
### Security Risk
### Recommended Investigation
### SOC Assessment
If the evidence does not answer the question,
say that there is insufficient evidence.
"""
 headers = {
 "Authorization": f"Bearer {OPENROUTER_API_KEY}",
 "Content-Type": "application/json"
 }
 payload = {
 "model": OPENROUTER_MODEL,
 "messages": [
 {"role": "system", "content": SYSTEM_PROMPT},
 {"role": "user", "content": prompt}
Wazuh SOC Chatbot — Complete Configuration + Commands Page 6
 ],
 "temperature": 0.2
 }
 response = requests.post(
 OPENROUTER_URL,
 headers=headers,
 json=payload,
 timeout=60
 )
 response.raise_for_status()
 result = response.json()
 return result["choices"][0]["message"]["content"]
if __name__ == "__main__":
 sample = [{
 "timestamp": "2026-10-01T10:35:00Z",
 "agent": {"name": "wazuh-server"},
 "rule": {
 "description": "Successful sudo to ROOT executed",
 "level": 3
 }
 }]
 print(analyze_alerts(sample))
PY
