from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    organization: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    organization: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tenders(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    value_max: Optional[float]=None
    deadline_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTenders(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    value_max: Optional[float]=None
    deadline_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserTenders(BaseModel):
    user_id: int
    tender_id: int
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserTenders(BaseModel):
    user_id: int
    tender_id: int
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AlertRules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAlertRules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTenders(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    value_max: Optional[Any]=None
    deadline_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTendersId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    department: Optional[str]=None
    value_max: Optional[Any]=None
    deadline_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlertRules(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertRulesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    keywords: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserTenders(BaseModel):
    user_id: Union[int, float] = Field(...)
    tender_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserTendersUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    tender_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    organization: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    organization: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTendersIdQueryParams(BaseModel):
    """Query parameter validation for get_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTendersIdQueryParams(BaseModel):
    """Query parameter validation for delete_tenders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertRulesIdQueryParams(BaseModel):
    """Query parameter validation for get_alert_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserTendersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_tenders_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertRulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_alert_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserTendersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_tenders_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
