from pydantic import BaseModel, Field
from typing import Optional, List

class User(BaseModel):
    username: Optional[str] = Field(
        alias="name",
        title="The Username",
        description="This is the username of the user",
        min_length=1,
        default=None
    )

    liked_posts: list[int] = Field(
        description="Array of post IDs the user liked"
    )


class FullUserProfile(User):
    short_description: str
    long_bio: str

class MultipleUsersResponse(BaseModel):
    users: list[FullUserProfile]
    total: int

class CreateUserResponse(BaseModel):
    user_id: int

