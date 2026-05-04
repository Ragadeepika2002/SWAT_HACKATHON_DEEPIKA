import json
import os
import re
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Azure OpenAI Client
# Note: Ensure these variable names match exactly what is in your .env file
client = AzureOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    api_version=os.getenv("OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("OPENAI_AZURE_ENDPOINT"),
)

def call_llm(system_prompt: str, user_prompt: str):
    """
    Calls the Azure OpenAI LLM with a system/user split and enforces JSON mode.
    This ensures consistent, parseable outputs for the Copilot dashboard.
    """
    deployment_name = os.getenv("OPENAI_AZURE_DEPLOYMENT")
    
    try:
        response = client.chat.completions.create(
            model=deployment_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,  # Lowered for deterministic output
            response_format={"type": "json_object"}  # Forces JSON response
        )
        return response.choices[0].message.content
    except Exception as e:
        # Fallback for API errors - returning a JSON string so safe_json_loads doesn't crash
        return json.dumps({"error": f"API Call Failed: {str(e)}"})

def safe_json_loads(text):
    """
    Cleans and parses LLM output into a Python dictionary.
    Handles potential markdown blocks if JSON mode wasn't strictly followed.
    """
    if not text:
        return {"error": "Empty response from LLM"}
        
    text = text.strip()
    
    # Remove Markdown code blocks if they exist
    if text.startswith("```"):
        # This regex removes the opening ```json or ``` and the closing```
        text = re.sub(r'^```(?:json)?\s*', '', text)
        text = re.sub(r'\s*```$', '', text)

    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e}")
        print(f"Raw Text causing error: {text[:200]}...") # Print first 200 chars to debug
        return {"error": f"Invalid JSON format: {str(e)}"}