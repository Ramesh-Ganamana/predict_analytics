import google.generativeai as genai
from .prompts import build_prompt

def generate_ai_response(question, available_files, api_key, detailed=False):
    """
    Generate AI response based on user question and available data.

    Args:
        question (str): User's query
        available_files (dict): Dictionary of {file_name: DataFrame}
        api_key (str): Gemini API key
        detailed (bool): If True → detailed explanation, else concise answer
    """
    genai.configure(api_key=api_key)

    try:
        # Build the prompt (concise by default)
        prompt = build_prompt(question, detailed)

        # Configure model
        model = genai.GenerativeModel("gemini-2.0-flash")
        generation_config = {"temperature": 0.1, "top_p": 0.95, "top_k": 40}

        # Generate response
        result = model.generate_content(prompt, generation_config=generation_config)
        response_text = result.text if hasattr(result, "text") else result.candidates[0].content.parts[0].text

        return response_text.strip(), False

    except Exception as e:
        return f"Error generating response: {str(e)}", False
