import praw
import os
import json
from crewai.tools import BaseTool
from dotenv import load_dotenv
from typing import ClassVar

load_dotenv()

class RedditListenerTool(BaseTool):
    name: str = "reddit_listener_tool"
    description: str = (
        "Fetches the 10 most recent Reddit posts or comments from the 'techsupport' subreddit "
        "matching the provided search keywords. "
        "Parameter 'keywords' should be a single word or phrase (e.g., 'Windows crash', 'blue screen')."
    )


    def _run(self, keywords: str, **kwargs) -> str:
        """
        Search Reddit's 'techsupport' subreddit for posts containing the given keyword(s).

        Args:
            keywords (str): A search phrase or comma-separated list of terms to filter results.
                            Example: 'wifi issue', 'Windows crash'.
        Returns:
            str: JSON string of matching Reddit posts with fields: title, url, score, content.
            
        """
        reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT", "brand-listener-bot")
        )

        try:
            results = []
            for submission in reddit.subreddit("techsupport").search(keywords, limit=10):
                results.append({
                    "title": submission.title,
                    "url": submission.url,
                    "score": submission.score,
                    "content": submission.selftext
                })
            return json.dumps(results, indent=2)
        except Exception as e:
            return json.dumps({"error": str(e)})
