# from openai import OpenAI
# from dotenv import load_dotenv
# import os

# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# resp = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages= [{"role": "system", "content": "You are a helpful Python tutor."},
#         {"role": "user", "content": "Explain list vs tuple in Python in exactly 5 bullet points, using Markdown format."}
#     ],
#     temperature=0.7,
#     max_tokens=200
# )
# print(resp.choices[0].message.content)


# prompt_with_vars.py

# from openai import OpenAI
# from dotenv import load_dotenv
# import os

# load_dotenv()

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# topic = "vector databases"
# audience = "beginners"
# words = 120

# prompt = f"Explain {topic} for {audience} in ~{words} words. Add a tiny example."

# resp = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[
#         {"role": "system", "content": "You are a clear, concise technical writer."},
#         {"role": "user", "content": prompt}
#     ],
#     temperature=0.5,
#     max_tokens=300
# )

# print(resp.choices[0].message.content)





# from openai import OpenAI
# from dotenv import load_dotenv
# import os, json, re

# # Load environment variables
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# # Input text
# text = """Event :Data Summit 2025 will be held on 22 Sept 2025 in Bengaluru.
# Speakers :Dr.Rao,Anita Desai.
# Contact :info@datasummit.example"""

# # Prompt with f-string (important!)
# prompt = f"""
# Extract fields from the text and return ONLY valid JSON with keys:
# event_name, date, city, speakers (array), contact_email.

# Text: {text}
# """

# # Call OpenAI API
# resp = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[
#         {"role": "system", "content": "You are a clear, concise technical writer."},
#         {"role": "user", "content": prompt}
#     ],
#     temperature=0,
#     max_tokens=300
# )

# # Get raw response
# raw = resp.choices[0].message.content.strip()

# # ---- Extract only JSON part ----
# # If response is wrapped in ```json ... ```
# match = re.search(r"\{.*\}", raw, re.DOTALL)
# if match:
#     raw = match.group(0)

# # Parse JSON
# data = json.loads(raw)

# print(data)




# import time, os
# from openai import OpenAI
# from openai import APIError, APIConnectionError, RateLimitError, AuthenticationError
# from dotenv import load_dotenv

# # Load environment variables
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def ask(model: str, messages: list, *, retries: int = 3, backoff: int = 2):
#     """Call OpenAI Chat API with retry and exponential backoff."""
#     for attempt in range(1, retries + 1):
#         try:
#             return client.chat.completions.create(
#                 model=model,
#                 messages=messages,
#                 temperature=0.2,
#                 max_tokens=300
#             )
#         except RateLimitError as e:
#             if attempt == retries:
#                 raise
#             time.sleep(backoff ** attempt)  # exponential backoff
#         except (APIConnectionError, APIError, AuthenticationError) as e:
#             if attempt == retries:
#                 raise
#             time.sleep(backoff * attempt)  # linear backoff for other errors

# # Example usage
# resp = ask("gpt-3.5-turbo",
#     [
#         {"role": "system", "content": "You are reliable and concise."},
#         {"role": "user", "content": "Give 3 bullet points on the benefits of unit testing."}
#     ]
# )

# print(resp.choices[0].message.content)



from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

coster_prompt = """
Context: You are a career coach for mid-career professionals.
Objective: Improve a 2-paragraph resume summary.
Style: Clear, impact-focused, avoid buzzwords.
Tone: Encouraging and professional.
Audience: Hiring managers at Saas firms.
Response: Return a revised summary (120 150 words) and 3 bullet suggestions.
"""
resp = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a clear, concise technical writer."},
        {"role": "user", "content": coster_prompt}
    ],
    temperature=1.1,
    max_tokens=300
)

print(resp.choices[0].message.content)









