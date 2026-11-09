from pydantic import BaseModel
from typing import List

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper


class NewsRequest(BaseModel):
    topics: List[str]
    source_type: str