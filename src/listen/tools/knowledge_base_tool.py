import json
import os
from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource

text_file_source= TextFileKnowledgeSource(file_path=["../../knowledge_base/troubleshooting.txt"])


