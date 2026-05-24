# ==========================================
# IMPORT REQUIRED LIBRARIES
# ==========================================

from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()


# ==========================================
# LOAD HUGGINGFACE TOKEN
# ==========================================

HF_TOKEN = os.getenv("HF_TOKEN")

print("HF TOKEN EXISTS:", HF_TOKEN is not None)


# ==========================================
# CREATE HUGGINGFACE CLIENT
# ==========================================

client = InferenceClient(

    token=HF_TOKEN
)


# ==========================================
# FUNCTION TO GENERATE AI RESPONSE
# ==========================================

def get_llm_response(prompt):

    try:

        print("Sending request to HuggingFace...")


        # ----------------------------------
        # SEND CHAT COMPLETION REQUEST
        # ----------------------------------

        response = client.chat_completion(

            model="meta-llama/Llama-3.2-1B-Instruct",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            max_tokens=300
        )


        # ----------------------------------
        # EXTRACT RESPONSE
        # ----------------------------------

        result = response.choices[0].message.content

        print("LLM response generated successfully")

        return result


    except Exception as e:

        print("LLM ERROR:")
        print(str(e))

        return f"Error generating response: {str(e)}"