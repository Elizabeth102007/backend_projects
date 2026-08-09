from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import status

from pydantic import BaseModel


app = FastAPI()


class ProductCreate(BaseModel):
    name: str
    price: float


class ProductResponse(
    ProductCreate
):
    id: int


products = {}


@app.post(
    "/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_product(
    product: ProductCreate
):

    product_id = len(products) + 1

    new_product = {
        "id": product_id,
        **product.model_dump()
    }

    products[product_id] = new_product

    return new_product


@app.get(
    "/products",
    response_model=list[
        ProductResponse
    ]
)
async def get_products():

    return list(
        products.values()
    )


@app.get(
    "/products/{product_id}",
    response_model=ProductResponse
)
async def get_product(
    product_id: int
):

    product = products.get(
        product_id
    )

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@app.delete(
    "/products/{product_id}"
)
async def delete_product(
    product_id: int
):

    product = products.pop(
        product_id,
        None
    )

    if product is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "message": "Product deleted"
    }