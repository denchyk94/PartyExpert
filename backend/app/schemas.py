from pydantic import BaseModel, ConfigDict


class CategoryOut(BaseModel):
    id: int
    slug: str
    name: dict[str, str]
    image_url: str

    model_config = ConfigDict(from_attributes=True)


class ProductOut(BaseModel):
    id: int
    slug: str
    category_id: int
    category_slug: str
    name: dict[str, str]
    description: dict[str, str]
    price: float
    currency: str
    image_url: str
    stock: int

    model_config = ConfigDict(from_attributes=True)


class CartItemIn(BaseModel):
    product_id: int
    quantity: int = 1


class CartItemUpdate(BaseModel):
    quantity: int


class CartItemOut(BaseModel):
    id: int
    product: ProductOut
    quantity: int
    line_total: float


class CartOut(BaseModel):
    session_id: str
    items: list[CartItemOut]
    total: float
    item_count: int
