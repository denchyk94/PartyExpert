import uuid

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Cart, CartItem, Product
from app.schemas import CartItemIn, CartItemOut, CartItemUpdate, CartOut
from app.serializers import product_to_out

router = APIRouter(prefix="/api/cart", tags=["cart"])


def _get_or_create_cart(db: Session, session_id: str | None) -> Cart:
    if not session_id:
        session_id = uuid.uuid4().hex
    cart = db.query(Cart).filter(Cart.session_id == session_id).first()
    if not cart:
        cart = Cart(session_id=session_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)
    return cart


def _build_cart_out(db: Session, cart: Cart) -> CartOut:
    items = (
        db.query(CartItem)
        .options(joinedload(CartItem.product).joinedload(Product.category))
        .filter(CartItem.cart_id == cart.id)
        .all()
    )
    out_items: list[CartItemOut] = []
    total = 0.0
    count = 0
    for item in items:
        line_total = round(item.product.price * item.quantity, 2)
        total += line_total
        count += item.quantity
        out_items.append(
            CartItemOut(
                id=item.id,
                product=product_to_out(item.product),
                quantity=item.quantity,
                line_total=line_total,
            )
        )
    return CartOut(
        session_id=cart.session_id,
        items=out_items,
        total=round(total, 2),
        item_count=count,
    )


@router.get("", response_model=CartOut)
def get_cart(
    x_session_id: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    cart = _get_or_create_cart(db, x_session_id)
    return _build_cart_out(db, cart)


@router.post("/items", response_model=CartOut)
def add_item(
    payload: CartItemIn,
    x_session_id: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    if payload.quantity < 1:
        raise HTTPException(status_code=400, detail="Quantity must be at least 1")

    product = db.query(Product).filter(Product.id == payload.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    cart = _get_or_create_cart(db, x_session_id)
    item = (
        db.query(CartItem)
        .filter(CartItem.cart_id == cart.id, CartItem.product_id == product.id)
        .first()
    )
    if item:
        item.quantity += payload.quantity
    else:
        item = CartItem(cart_id=cart.id, product_id=product.id, quantity=payload.quantity)
        db.add(item)
    db.commit()
    return _build_cart_out(db, cart)


@router.patch("/items/{item_id}", response_model=CartOut)
def update_item(
    item_id: int,
    payload: CartItemUpdate,
    x_session_id: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    cart = _get_or_create_cart(db, x_session_id)
    item = (
        db.query(CartItem)
        .filter(CartItem.id == item_id, CartItem.cart_id == cart.id)
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    if payload.quantity < 1:
        db.delete(item)
    else:
        item.quantity = payload.quantity
    db.commit()
    return _build_cart_out(db, cart)


@router.delete("/items/{item_id}", response_model=CartOut)
def remove_item(
    item_id: int,
    x_session_id: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    cart = _get_or_create_cart(db, x_session_id)
    item = (
        db.query(CartItem)
        .filter(CartItem.id == item_id, CartItem.cart_id == cart.id)
        .first()
    )
    if item:
        db.delete(item)
        db.commit()
    return _build_cart_out(db, cart)


@router.delete("", response_model=CartOut)
def clear_cart(
    x_session_id: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    cart = _get_or_create_cart(db, x_session_id)
    db.query(CartItem).filter(CartItem.cart_id == cart.id).delete()
    db.commit()
    return _build_cart_out(db, cart)
