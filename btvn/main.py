from fastapi import fastapi,HTTPException,status,depends
from database import base,engine,get_db
from schemas import menuitemcreate
from sqlalchemy.orm import session
from crud import get_all,delete_menu,post_menu,get_menu_id,update_menu

base.metadata.create_all(bind=engine)

app=fastapi()

@app.get("/menu",response_model= list[menuitemcreate],status_code=status.HTTP_200_OK)
def get_all_menu(db:session=depends(get_db)):
    return get_all(db)

@app.post("/menu",response_model= list[menuitemcreate],status_code=status.HTTP_201_OK)
def post_menu(doc:menuitemcreate,db:session=depends(get_db)):
    return post_menu(db,doc)

@app.delete("/menu/{id}",response_model= list[menuitemcreate],status_code=status.HTTP_200_OK)
def delete_menu(id:int,db:session=depends(get_db)):
    check = delete_menu(id,db)
    if check ==1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="không tìm thấy")
    return check 

@app.get("/menu/{id}",response_model= menuitemcreate,status_code=status.HTTP_200_OK)
def get_id_menu(id:int,db:session=depends(get_db)):
    check_menu =get_menu_id(id,db)
    if check_menu==1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="không tìm thấy")
    return check_menu

@app.put("/menu/{id}",response_model= menuitemcreate,status_code=status.HTTP_200_OK)
def update_menu_id(id:int,doc:menuitemcreate,db:session=depends(get_db)):
    update=update_menu(id,db,doc)
    if update ==1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="không tìm thấy")
    return update
























