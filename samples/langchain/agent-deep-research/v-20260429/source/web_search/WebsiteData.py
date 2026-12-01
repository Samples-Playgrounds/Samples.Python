from pydantic import BaseModel, Field
from typing import List, Optional, Union

class WebsiteData(BaseModel):
    """
    Represents structured data extracted from a website.
    """

    url: str
    title: Optional[str] = None
    snippet: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    date: Optional[str] = None
    language: Optional[str] = None
    engine: Optional[str] = None
    engines: Optional[List[str]] = None
    score: Optional[float] = None
    category: Optional[str] = None
    published_date: Optional[str] = None
    extracted_at: Optional[str] = None
    success: bool = True
