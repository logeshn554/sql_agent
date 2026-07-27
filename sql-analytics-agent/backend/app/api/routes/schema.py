"""GET /api/schema endpoint returns database schema tree.

We use the schema_service to introspect tables and columns.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from ...dependencies import get_current_user, User
from ...services.schema_service import get_schema_tree

router = APIRouter()

class SchemaResponse(BaseModel):
    schema: dict

@router.get("/schema", response_model=SchemaResponse)
async def schema_endpoint(user: User = Depends(get_current_user)):
    try:
        schema = await get_schema_tree()
        return SchemaResponse(schema=schema)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
