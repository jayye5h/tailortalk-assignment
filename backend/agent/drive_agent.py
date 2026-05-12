import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

from agent.prompts import get_system_prompt
from services.google_drive import search_files
from validators.query_validator import validate_query

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_drive_query(user_input, history=None):
    messages = [SystemMessage(content=get_system_prompt())]
    
    # Add only the most recent previous user message for context
    if history:
        # Find the last user message before the current one
        previous_user_messages = [msg for msg in history if msg["role"] == "user"]
        if previous_user_messages:
            last_previous_user = previous_user_messages[-1]
            messages.append(HumanMessage(content=f"Previous request: {last_previous_user['content']}"))
            # Also include the assistant's response to that message if available
            # Find the assistant message that came after this user message
            user_index = history.index(last_previous_user)
            for i in range(user_index + 1, len(history)):
                if history[i]["role"] == "assistant":
                    assistant_content = history[i]["content"]
                    # Extract the generated query from the assistant response
                    if "```sql" in assistant_content:
                        start = assistant_content.find("```sql") + 6
                        end = assistant_content.find("```", start)
                        if end > start:
                            query = assistant_content[start:end].strip()
                            messages.append(SystemMessage(content=f"Previous query generated: {query}"))
                    break
    
    messages.append(HumanMessage(content=user_input))

    response = llm.invoke(messages)

    return response.content.strip().replace("\n", " ")


def drive_chat(user_input, history=None):
    try:
        query = generate_drive_query(user_input, history)

        validation = validate_query(query)

        if not validation["valid"]:
            return {
                "error": "Invalid query generated",
                "generated_query": query,
                "validation_errors": validation["errors"]
            }

        files = search_files(query)

        return {
            "user_query": user_input,
            "generated_query": query,
            "total_results": len(files),
            "files": files
        }

    except Exception as e:
        return {
            "error": str(e)
        }