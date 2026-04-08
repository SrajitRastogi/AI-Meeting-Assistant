from fastapi import APIRouter
from app.services.retriever import rag_retreiver
from app.services.llm import LLM
from pydantic import ValidationError, BaseModel
import json
import re

router = APIRouter()

# Initialize LLM once
llm_instance = LLM(llm=None)
llm_instance.initialiseLLM()
llm = llm_instance.getLLM()


def clean_llm_output(text: str) -> str:
    # 1. Extract JSON inside ```json ... ```
    match = re.search(r"```json(.*?)```", text, re.DOTALL)
    if match:
        return match.group(1).strip()

    # 2. Fallback: extract first {...} block
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0).strip()

    # 3. Last fallback
    return text.strip()


@router.get("/insights")
def get_insights():
    try:
        print("\n--- INSIGHTS START ---")

        # 1. Retrieve relevant chunks (broad query)
        retrieved_docs = rag_retreiver._retrieve(
            "action items decisions issues tasks problems meeting",
            top_k=5
        )

        if not retrieved_docs:
            return {"error": "No data found"}

        # 2. Build context
        context = "\n\n".join([doc["content"] for doc in retrieved_docs])

        print("\n--- CONTEXT ---")
        print(context[:500])
        print("--- END CONTEXT ---\n")

        # 3. Prompt (simple version first)
        prompt = f"""
            You are extracting structured insights from a meeting transcript.

            STRICT RULES:

            ACTION ITEMS:
            - Must have a clear owner (person name)
            - Must be an assigned task
            - Do NOT include decisions as action items
            - If no owner → DO NOT include in action_items

            DECISIONS:
            - Things the team agreed to do
            - Not assigned to a person

            ISSUES:
            - Problems or concerns mentioned
            - Merge similar issues into one clear sentence

            Return STRICT JSON:

            {{
            "action_items": [
                {{"owner": "string", "task": "string", "deadline": "string or null"}}
            ],
            "decisions": ["string"],
            "issues": ["string"]
            }}

            Context:
            {context}
            """

        response = llm.invoke(prompt)

        print("RAW LLM:", response.content)

        # Define InsightsResponse model
        class InsightsResponse(BaseModel):
            action_items: list[dict]
            decisions: list[str]
            issues: list[str]

        # 4. Try parsing JSON
        try:
            cleaned = clean_llm_output(response.content)
            parsed_json = json.loads(cleaned)

            validated = InsightsResponse(**parsed_json)
            return validated.dict()

        except Exception as e:
            print("Validation failed:", str(e))
            return {
                "error": "Invalid structured output",
                "raw_output": response.content
            }

    except Exception as e:
        return {"error": str(e)}