from fastapi import APIRouter
from schemas.name import NameIn, NameOut
from core.agent import genterate_names


router = APIRouter(prefix="/name")


@router.post("/",response_model=NameOut)
async def take_name(data: NameIn):
    name_result = await genterate_names(data)
    return NameOut(names=name_result.names)