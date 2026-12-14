from dotenv import load_dotenv
import os
import anthropic
load_dotenv()
key = os.getenv("ANTHROPIC_API_KEY")    
client = anthropic.Anthropic(api_key=key)