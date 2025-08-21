from crewai.tools import BaseTool 
from transformers import pipeline
from pydantic import BaseModel
import re

# pydantic Model
class CategorizerOutput(BaseModel):
    tone: str
    urgency: str

class CategorizerTool(BaseTool):
    name: str = "Categorizer Tool"
    description: str = "Analyzes Reddit post title, content, and score to determine tone and urgency. This tone and urgency generated can be used during ticket generation"
    output_json: type = CategorizerOutput

    class Config:
        extra = "allow"

    def __init__(self):
        super().__init__()
        # Load Hugging Face tone model once to save time
        self.tone_model = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=1
        )

    def _run(self, title: str, content: str, score: int) -> dict:
        # Combine title + content for tone analysis
        combined_text = f"{title}\n\n{content}"

        # Get tone from Hugging Face (unwrap nested list because of top_k=1)
        tone_prediction = self.tone_model(combined_text)[0][0]['label']

        # Determine urgency (simple heuristic)
        urgency = self._determine_urgency(title, content, score)

        return {"tone": tone_prediction, "urgency": urgency}

    def _determine_urgency(self, title: str, content: str, score: int) -> str:
        # Keyword-based urgency boost
        urgent_keywords = [
            "urgent", "asap", "immediately", "cannot access", "help needed",
            "critical", "emergency", "down", "issue", "problem"
        ]
        text = f"{title} {content}".lower()

        if any(re.search(rf"\b{k}\b", text) for k in urgent_keywords):
            return "high"

        if score >= 100:
            return "high"
        elif score >= 50:
            return "medium"
        else:
            return "low"


# Testing if it works       
if __name__ == "__main__":
    item = CategorizerTool()
    result = item._run(
        "My Lenovo PC works a bit slow", 
        "I'm completely frustrated by the rapid freezing of the desktop screen", 
        60
    )
    print(result)
