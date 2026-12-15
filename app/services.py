import os
from dotenv import load_dotenv
from groq import (
    Groq,
    APIError,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    InternalServerError
)
from fastapi import HTTPException
import logging

load_dotenv()

logging.basicConfig(
    filename = 'log.txt',
    filemode = 'a',
    format = '%(asctime)s - %(levelname)s - %(message)s',
    datefmt = '%Y-%m-%d %H:%M:%S',
    )


client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def summarize_description(description : str):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a helpful assistant which summarizes work-order descriptions, by preserving important technical details, in less than 3 sentences, never invent new information"},
                {"role": "user", "content": f"Summarize the following work-order description in less than 3 sentences: {description}"},
            ],
            model = "openai/gpt-oss-20b"
            )
    except AuthenticationError:
        logging.exception("Authentication error with Groq API. Check your API key.")
        raise HTTPException(status_code=502, detail="Invalid API key or authentication issue with Groq API")
    except RateLimitError:
        logging.exception("Rate limit exceeded when communicating with Groq API.")
        raise HTTPException(status_code=503, detail="Rate limit exceeded when communicating with Groq API")
    except APIConnectionError:
        logging.exception("Network connection error.")
        raise HTTPException(status_code=503, detail="Network connection issue when communicating with Groq API")
    except InternalServerError:
        logging.exception("Groq's Internal Server error")
        raise HTTPException(status_code=502, detail="Internal server error from Groq API")
    except APIError:
        logging.exception("API Error")
        raise HTTPException(status_code=502, detail="API fallback issue")
            
    return chat_completion.choices[0].message.content

