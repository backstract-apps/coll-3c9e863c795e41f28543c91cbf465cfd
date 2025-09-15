from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class People(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None


class ReadPeople(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True




class PostPeople(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PutPeopleId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True

