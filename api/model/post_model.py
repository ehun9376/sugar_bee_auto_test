from pydantic import BaseModel, ConfigDict, Field


class Wish(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    user_id: int = Field(alias="userId")
    title: str
    content: str
    region: str | None = None


class OthersWishResponse(BaseModel):
    wishes: list[Wish]
    count: int
