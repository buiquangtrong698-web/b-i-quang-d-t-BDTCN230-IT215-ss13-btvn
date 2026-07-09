from model import MenuItem
from schemas import menuitemcreate
from sqlalchemy.orm import session

# lấy tất cả
def get_all(db:session):
    check=db.query(MenuItem).all()
    return check

# thêm
def post_menu(db:session,doc:menuitemcreate):
    new_menu=MenuItem(
        id=doc.id,
        dish_name=doc.dish_name,
        dish_code=doc.dish_code,
        calorie_count=doc.calorie_count,
        price=doc.price,
        status=doc.status
    )
    db.add(new_menu)
    db.commit()
    db.refresh(new_menu)
    return new_menu

# xóa
def delete_menu(id:int,db:session):
    check=db.query(MenuItem).filter(id==MenuItem.id).first()
    if check is None:
        return 1
    db.delete(check)
    db.commit()

    return check

# lấy theo id
def get_menu_id(id:int,db:session):
    check_menu=db.query(MenuItem).filter(id==MenuItem.id).first()
    if check_menu is None:
        return 1
    return check_menu

# cập nhật
def update_menu(id:int,db:session,doc:menuitemcreate):
    update=db.query(MenuItem).filter(id==MenuItem.id).first()
    if update is None:
        return 1
    
    update.dish_name= doc.dish_name
    update.dish_code= doc.dish_code
    update.calorie_count= doc.calorie_count
    update.price= doc.price
    update.status=update.status

    db.commit()
    db.refresh(update)

    return update
    













