cat > ~/wazuh-soc-chatbot/indexer_client.py <<'PY'
import os
import requests
from dotenv import load_dotenv
load_dotenv()
INDEXER_URL = os.getenv("WAZUH_INDEXER", "https://127.0.0.1:9200")
INDEXER_USERNAME = os.getenv("WAZUH_INDEXER_USERNAME")
INDEXER_PASSWORD = os.getenv("WAZUH_INDEXER_PASSWORD")
SEARCH_URL = f"{INDEXER_URL}/wazuh-alerts-*/_search"
def get_alerts(size=5, keyword=None):
 if keyword:
 query = {
 "size": size,
 "sort": [{"timestamp": {"order": "desc"}}],
 "query": {
 "bool": {
 "should": [
 {"match": {"rule.description": keyword}},
 {"match": {"full_log": keyword}},
 {"match": {"decoder.name": keyword}},
 {"match": {"syscheck.path": keyword}},
 {"match": {"data.win.eventdata.image": keyword}},
 {"match": {"data.win.eventdata.targetFilename": keyword}},
 {"match": {"data.win.eventdata.commandLine": keyword}}
 ],
 "minimum_should_match": 1
 }
 }
 }
 else:
 query = {
Wazuh SOC Chatbot — Complete Configuration + Commands Page 4
 "size": size,
 "sort": [{"timestamp": {"order": "desc"}}],
 "query": {"match_all": {}}
 }
 response = requests.post(
 SEARCH_URL,
 auth=(INDEXER_USERNAME, INDEXER_PASSWORD),
 json=query,
 verify=False,
 timeout=30
 )
 response.raise_for_status()
 data = response.json()
 alerts = []
 for hit in data.get("hits", {}).get("hits", []):
 source = hit.get("_source", {})
 alerts.append({
 "timestamp": source.get("timestamp"),
 "agent": source.get("agent", {}),
 "manager": source.get("manager", {}),
 "rule": source.get("rule", {}),
 "decoder": source.get("decoder", {}),
 "data": source.get("data", {}),
 "full_log": source.get("full_log"),
 "location": source.get("location"),
 "id": source.get("id")
 })
 return alerts
if __name__ == "__main__":
 alerts = get_alerts(5)
 print(f"Retrieved {len(alerts)} alerts")
 for i, alert in enumerate(alerts, 1):
 rule = alert.get("rule", {})
 agent = alert.get("agent", {})
 print("-" * 50)
 print(f"Alert {i}")
 print(f"Timestamp: {alert.get('timestamp')}")
 print(f"Agent: {agent.get('name')}")
 print(f"Rule: {rule.get('description')}")
 print(f"Level: {rule.get('level')}")
PY
python -m py_compile indexer_client.py
python indexer_client.py
