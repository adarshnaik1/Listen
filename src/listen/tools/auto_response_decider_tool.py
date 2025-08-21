from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel
from transformers import pipeline


class AutoResponseDeciderTool(BaseTool):
    name :str ="Auto Response Decider Tool"
    description :str =(
        "This tool is used to decide wether to auto respond to a ticket"
    )
    class Config:
        extra = "allow"
    def __init__(self):
        super().__init__()
        self.classifier = pipeline("zero-shot-classification",
                      model="facebook/bart-large-mnli")
        
    def _run(self, title:str, content: str):
        combined_text = f"{title}\n\n{content}"
        candidate_labels = ["How to", "Complaint"]
        result = self.classifier(combined_text, candidate_labels)
        # Return the predicted label and scores
        return {
            "predicted_label": result["labels"][0],
            "scores": dict(zip(result["labels"], result["scores"]))
        }


if __name__=="__main__":
        item = AutoResponseDeciderTool()
        result = item._run(
            "where to find tool seetings",
            "how to use the lenovo dedicated toolset"
        )
        print(result)
