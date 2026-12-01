from pydantic import BaseModel, Field
from typing import List, Optional, Union

class WebsiteError(BaseModel):
    """
    Represents an error encountered during website data extraction.
    """

    query: str
    error: str
    extracted_at: datetime = Field(default_factory=datetime.now)
    success: bool = False
