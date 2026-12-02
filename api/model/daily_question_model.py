from pydantic import BaseModel, ConfigDict, Field


class DailyQuestion(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    content: str
    category: str
    scheduled_at: str = Field(alias="scheduledAt")


class MyDailyAnswer(BaseModel):
    id: int
    content: str
    visibility: str


class DailyQuestionItem(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    question: DailyQuestion
    answer_count: int = Field(alias="answerCount")
    my_answer: MyDailyAnswer | None = Field(default=None, alias="myAnswer")


class RecentDailyQuestionResponse(BaseModel):
    message: str
    items: list[DailyQuestionItem]
