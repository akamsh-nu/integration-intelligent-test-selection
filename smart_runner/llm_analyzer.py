import google.generativeai as genai
import json
import os

def analyze_impact_with_llm(changed_files):

    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        return []

    try:

        genai.configure(api_key=api_key)

        model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

        prompt = f"""
        Identify impacted workflows.

        Changed Files:
        {changed_files}

        Available Workflows:
        - Payment Workflow
        - User Workflow

        Return JSON array only.
        """

        response = model.generate_content(prompt)

        return json.loads(
            response.text
                .replace("```json", "")
                .replace("```", "")
                .strip()
        )

    except Exception as e:

        print(
            f"LLM Analysis Failed: {e}"
        )

        return []