from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    weight_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    weight_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    is_custom: Optional[int]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    is_custom: Optional[int]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    logged_at_dt: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    logged_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_value: Optional[float]=None
    start_date_dt: Optional[datetime.date]=None
    is_active: Optional[int]=None


class ReadGoals(BaseModel):
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_value: Optional[float]=None
    start_date_dt: Optional[datetime.date]=None
    is_active: Optional[int]=None
    class Config:
        from_attributes = True




class PostGoals(BaseModel):
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_value: Optional[Any]=None
    start_date_dt: Optional[Any]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_value: Optional[Any]=None
    start_date_dt: Optional[Any]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    weight_kg: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    weight_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    is_custom: Optional[int]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
