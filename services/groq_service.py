from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

def chat_completion(system_prompt, messages, temperature=0.2, max_tokens=900):
    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file and restart Streamlit.")

    client = Groq(api_key=GROQ_API_KEY)
    api_messages = [{"role": "system", "content": system_prompt}]
    for message in messages:
        role = message.get("role")
        content = message.get("content", "")
        if role in {"user", "assistant"} and content:
            api_messages.append({"role": role, "content": content})

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=api_messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content or "I could not generate a response."
