#3.2
from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List

router = APIRouter()

sample_products = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99},
]

@router.get("/product/{product_id}")
async def get_product(product_id: int):
    for prod in sample_products:
        if prod["product_id"] == product_id:
            return prod
    raise HTTPException(status_code=404, detail="Product not found")

@router.get("/products/search")
async def search_products(
    keyword: str,
    category: Optional[str] = None,
    limit: int = Query(10, ge=1)
):
    results = [
        prod for prod in sample_products
        if keyword.lower() in prod["name"].lower()
        and (category is None or prod["category"].lower() == category.lower())
    ]
    return results[:limit]