import sys
import os
from dotenv import load_dotenv

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from src.listen.tools.reddit_listner_tool import RedditListenerTool

load_dotenv()

tool = RedditListenerTool()
print(tool._run("python"))
