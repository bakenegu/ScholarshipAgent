from ast import Str
from optparse import Option
from typing import List, Optional ,Dict,Any
from pydantic import BaseModel,HttpUrl
class UserProfile(BaseModel):
    name: str
    degree: str
    gpa:Optional[float]=None
    country:str
    field:str
    language:List[str]=["English"]
class Scholarship(BaseModel):
    name: str
    url: HttpUrl
    provider:Optional[str]=None
    country:Optional[str]=None
    degree_level:Option[str]=None
    funding_type:Option[str]=None
    deadline:Optional[str]=None
    eligibility:Optional[str]=None
    notes:Optional[str]=None
    score:Optional[str]=None
class ResearchState(BaseModel):
    user_profile:UserProfile
    query:str
    refined_queries: List[str]=[]
    urls:List[str]=[]
    raw_pages:Dict[str,str]={}
    scholarships:List[Scholarship]=[]
    selected_url:Optional[str]=None
    draft_statement:Optional[str]=None
    debug:Dict[str,Any]={}