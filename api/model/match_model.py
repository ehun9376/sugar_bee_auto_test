from pydantic import BaseModel, ConfigDict, Field


class MatchUser(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    name: str
    age: int
    liked_at: str | None = Field(default=None, alias="likedAt")


class MatchesResponse(BaseModel):
    matches: list[dict]
    count: int


class LikedMeResponse(BaseModel):
    success: bool
    data: list[dict]


class LikesSentResponse(BaseModel):
    success: bool
    data: list[MatchUser]
