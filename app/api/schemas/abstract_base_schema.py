from typing import Optional

from pydantic import BaseModel


# define the abstract base schema to hold the common properties
class AbstractBaseSchema(BaseModel):
    __abstract__ = True

    id: Optional[int]
