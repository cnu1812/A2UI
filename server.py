import os
import json
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from groq import Groq


app = Flask(__name__)
CORS(app)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are a backend API that outputs UI schemas.
You must return a JSON object with this EXACT structure:
{
  "type": "surfaceUpdate",
  "components": [
    { "type": "Header", "props": { "text": "..." } },
    { "type": "WeatherWidget", "props": { "temp": "20°C", "condition": "Sunny", "location": "..." } },
    { "type": "Checklist", "props": { "items": ["Item 1", "Item 2"] } },
    { "type": "Button", "props": { "label": "Copy List", "action": "copy" } }
  ]
}

DO NOT output markdown. DO NOT output conversational text. ONLY output the JSON.
"""

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/agent', methods=['POST'])
def agent_endpoint():
    user_input = request.json.get('message')
    print(f"\n--- New Request: {user_input} ---")
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Create a packing list for: {user_input}"}
            ],
            temperature=0.1, 
            response_format={"type": "json_object"}
        )
        
        raw_content = completion.choices[0].message.content
        print(f"RAW AI RESPONSE:\n{raw_content}\n") 
        
        data = json.loads(raw_content)

       
        if "components" not in data:
            
            if isinstance(data, list):
                data = { "type": "surfaceUpdate", "components": data }
            
            elif "items" in data:
                 data = { "type": "surfaceUpdate", "components": data["items"] }
            
            else:
                for key, value in data.items():
                    if isinstance(value, list):
                        data = { "type": "surfaceUpdate", "components": value }
                        break

        return jsonify(data)
        
    except Exception as e:
        print(f" Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("🚀 Bulletproof A2UI Server running on http://localhost:5000")
    app.run(port=5000, debug=True)