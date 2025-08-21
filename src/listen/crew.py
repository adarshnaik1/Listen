# src/reddit_ticket_crew.py
from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew
from transformers import pipeline

 
from tools.reddit_listner_tool import RedditListenerTool 
from tools.categorizer_tool import CategorizerTool
from tools.auto_response_decider_tool import AutoResponseDeciderTool

keyword=input("Enter the brand name which you are interested in:")

@CrewBase
class RedditTicketCrew:
    """Crew that listens to Reddit and formats tickets."""

    # --- Agents ---
    @agent
    def reddit_listener_agent(self) -> Agent:
        return Agent(
            role="Reddit Listener",
            goal=f"Fetch latest posts  which talk about {keyword} from a given subreddit in fixed JSON format.",
            backstory=(
                "An expert in monitoring Reddit for relevant content, "
                "using the official Reddit API to fetch and return structured JSON."
            ),
            tools=[RedditListenerTool()],
            verbose=True
        )

    @agent
    def ticket_formatter_agent(self) -> Agent:
        return Agent(
            role="Ticket Formatter",
            goal="Convert Reddit JSON posts into structured tickets with fixed schema.",
            backstory=(
                "A detail-oriented assistant that creates tickets for the operations team "
                "from Reddit content, ensuring correct fields,priority, tone and urgency. The tone and urgency can be found from the CategorizerTool"
            ),
            tools=[CategorizerTool()],
            verbose=True
        )
    @agent
    def ticket_standardizer_agent(self)-> Agent :
        return Agent(
            role="ticket standardizer",
            goal="Convert the tickets received from the formatter into a standardized form",
            backstory=(
                "A detail oriented assistant who converts raw tickets into standardized, readable and to the point format \
                 so that the tickets can be passed upstream with proper information"
            ),
            verbose=True

        )
    @agent
    def responder(self)-> Agent :
        return Agent(
            role="Auto Responder Agent",
            goal="Automatically respond to the ticket received ",
            backstory=(
                "A detail oriented assistant who automatically responds to the user tickets if the ticket is approved \
                for auto resonse by the upstream tools"
            ),
            verbose=True

        )
    @agent
    def auto_response_decider_agent(self) -> Agent:
        return Agent(
            role="Auto Response Decider Agent",
            goal="Decide whether a ticket should be auto-responded to using intent classification.",
            backstory=(
                "An assistant that uses NLP to classify tickets as informational or complaints, and determines if auto-response is appropriate."
            ),
            tools=[AutoResponseDeciderTool()],
            verbose=True
        )

    # --- Tasks ---
    @task
    def fetch_reddit_posts_task(self) -> Task:
        return Task(
            description=(
                f"Fetch the latest 5 posts from the predefined subreddit which are related to the topic {keyword} "
                "and return them in fixed JSON format."
            ),
            expected_output="JSON array of Reddit posts with title, author, date, url, upvotes, content.",
            agent=self.reddit_listener_agent()
        )
    

    @task
    def format_tickets_task(self) -> Task:
        return Task(
            description=(
                "Take the Reddit posts JSON and create tickets in the format:\n"
                "{ 'ticket_title': str, 'date': str, 'content': str, "
                "'priority': str, 'team_assigned': str ,'tone' : str, 'urgency': str }\n"
                "Set 'priority' based on upvotes (>=100 = High, >=50 = Medium, else Low). "
                "Set 'team_assigned' to 'Social Media Monitoring'."
                "Set 'tone' and 'urgency' based on the outputs received by the agent"
            ),
            expected_output="JSON array of tickets following the specified schema without the syntax highlighter like ```json ```",
            agent=self.ticket_formatter_agent(), # validation step can be added using out_put
            output_file="test.json"
        )
    @task
    def standardize_tickets(self)-> Task :
        return Task(
            description=(
            "Take the Reddit posts JSON and create tickets in the format:\n"
            "{ 'ticket_title': str, 'date': str, 'content': str, 'priority': str, 'team_assigned': str, 'tone': str, 'urgency': str, "
            "'issue_summary': str, 'environment_details': str, 'category': str, 'status': str }\n"
            "Rephrase title and content for clarity and brevity, removing emotional or irrelevant language and standardizing the format. "
            "Set 'priority' based on upvotes (>=100 = High, >=50 = Medium, else Low). "
            "Set 'team_assigned' to 'Social Media Monitoring'. "
            "Set 'tone' and 'urgency' based on the outputs received by the agent. "
            "Add 'issue_summary' as a concise summary of the problem based on the content, 'environment_details' for OS, device, etc., "
            "'category' as hardware, software, network, or others, and 'status' set to 'unresolved' by default. "
            "Output must be a JSON array of tickets following the specified schema, without syntax highlighting."
            "Status must be unresolved by default"
        ),
            expected_output="JSON array of standardized tickets following the specified schema without the syntax highlighter like ```json ```",
            agent=self.ticket_standardizer_agent(), # validation step can be added using out_put
            output_file="finalop.json"
        )
    @task
    def auto_response_decider_task(self) -> Task:
        return Task(
            description=(
                "Analyze each ticket from standardized tickets and decide if it should be auto-responded to. "
                "Use the AutoResponseDeciderTool to classify the ticket as 'how to' or complaint. "
                
                
            ),
            expected_output="A Json array containing the objects with title and the content of auto response chosen tickets",
            agent=self.auto_response_decider_agent(),
            output_file="auto_response_decisions.json"
        )

    # --- Crew ---
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[
                self.reddit_listener_agent(),
                self.ticket_formatter_agent(),
                self.ticket_standardizer_agent(),
                self.auto_response_decider_agent()
            ],
            tasks=[
                self.fetch_reddit_posts_task(),
                self.format_tickets_task(),
                self.standardize_tickets(),
                self.auto_response_decider_task()
            ],
            process=Process.sequential,
            verbose=True
        )


if __name__ == "__main__":
    crew_instance = RedditTicketCrew().crew()
    result = crew_instance.kickoff()
    print("\n=== Final Tickets Output ===")
    print(result)
