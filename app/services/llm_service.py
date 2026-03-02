import time
from openai import OpenAI 
from ..core.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_llm_response(prompt: str, temperature: float):
    try:
        start_time = time.time()
        response = client.chat.completions.create(
        model="gpt-4o-mini",

        messages=[
            {"role": "system", "content":"You are a helpful assistant."},
            {"role": "user" , "content": prompt}
        ],
        temperature = temperature
          )
        
        end_time = time.time()

        tokens = response.usage.total_tokens
        estimated_cost = tokens * 0.00000015
        
        return {
        "response": response.choices[0].message.content,
        "tokens_used": response.usage.total_tokens,
        "estimated_cost_usd":round(estimated_cost,6),
        "response_time_seconds": round(end_time - start_time, 2)
        }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
            }
