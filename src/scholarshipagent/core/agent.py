from typing import TypedDict
from langgraph.graph import StateGraph,END
from .models import UserProfile,Scholarship

class State(TypedDict,total=False):
    user_profile: UserProfile
    query:str
    refined_queries: list[str]
    urls: list[str]
    raw_pages:dict[str,str]
    scholarships:list[Scholarship]
    selected_url:str | None
    draft_statement:str | None
    debug: dict


