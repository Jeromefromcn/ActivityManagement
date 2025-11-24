from typing import Optional

from sqlmodel import SQLModel, Field


# define the abstract base model to hold the common properties
class AbstractBaseModel(SQLModel):
    __abstract__ = True

    id: Optional[int] = Field(default = None, primary_key = True)
