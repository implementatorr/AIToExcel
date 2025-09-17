from openai import OpenAI
from openai import OpenAIError
from src.config import OPENAI_API_KEY, GPT_MODEL
from src.gpt_instructions import instruction
from src.utils import logger  # custom logger

client = OpenAI(api_key=OPENAI_API_KEY)

def get_gpt_response(prompt: str) -> dict:
    try:
        logger.info(f"GPT model: {GPT_MODEL} | Prompt: {prompt}")

        response = client.responses.create(
            model=GPT_MODEL,
            truncation='auto',
            temperature=0.2,
            instructions=instruction,
            input=prompt
        )

        output = response.output_text.strip()
        success = output.lower() != "invalid request error"

        if success:
            logger.info(f"GPT returned a valid response: {output}")
        else:
            logger.warning("GPT returned an invalid request error")

        return {
            "success": success,
            "text": output
        }

    except OpenAIError as e:
        logger.error(f"OpenAI API error: {e}")
        return {
            "success": False,
            "text": str(e)
        }

    except Exception as e:
        logger.error(f"Unexpected error during GPT request: {e}")
        return {
            "success": False,
            "text": str(e)
        }
