from fastapi import APIRouter
from app.schemas.user import User

router = APIRouter(prefix="/user")


@router.get("/{id_user}")
def get_user(id_user: int):
    return {"tset": id_user}


@router.get("/")
def get_all():
    response = User()
    return {"msg": "test"}


# @router.post('/')
# def post_data(data):
#     response = requests.Request.get(data)
#     print(response)
#
#
# @router.put('/')
# def update_data():
#     pass