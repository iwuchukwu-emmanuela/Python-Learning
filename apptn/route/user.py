import logging
from apptn.dependencies import rate_limit

from fastapi import APIRouter, Depends, status
from fastapi.responses import Response
from apptn.schemas.user import (
    CreateUserResponse,
    FullUserProfile,
    MultipleUsersResponse
)

from apptn.services.user import UserService


logger = logging.getLogger(__name__)
  


def create_user_router() -> APIRouter:
    router = APIRouter(
        prefix="/user",
        tags=["user"],
        dependencies=[Depends(rate_limit)]
    )
    
    user_service = UserService()

    @router.get("/dummy")
    async def test_response_code() -> Response:
        return Response(status_code=status.HTTP_204_NO_CONTENT)

   
    @router.get("/all", response_model=MultipleUsersResponse)
    async def get_all_users_paginated(
        start: int = 0,
        limit: int = 2
    ):
        users, total = await user_service.get_all_users_with_pagination(
        start, limit
        )
        formatted_users = MultipleUsersResponse(
            users=users,
            total=total
        )
        return formatted_users
    
    
    @router.get("/{user_id}", response_model=FullUserProfile)
    async def get_user_by_id(user_id: int): 
        
        full_user_profile = await user_service.get_user_info(user_id)
        

        return full_user_profile

    @router.put("/{user_id}")
    async def update_user(
        user_id: int,
        full_profile_info: FullUserProfile
    ):
        await user_service.create_update_user(full_profile_info, user_id)
        return None

        
    @router.delete("/{user_id}")
    async def remove_user(user_id: int):
        logger.debug("This is debug log")
        logger.info(f"About to delete user_id: {user_id}")
     
        await user_service.delete_user(user_id)


    @router.post("/", response_model=CreateUserResponse, status_code=201)
    async def add_user(full_profile_info: FullUserProfile):
        user_id = await user_service.create_update_user(full_profile_info)

        print(
            "doc string of create_update_user:\n",
            user_service.create_update_user.__doc__
        )

        response = CreateUserResponse(user_id=user_id)
        return response

    return router
