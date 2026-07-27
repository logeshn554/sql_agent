"""POST /api/query endpoint that runs the LangGraph agent.

Accepts JSON:
    {
        "query": str,
        "database": str,  # optional identifier, not used in stub
        "session_id": str
    }
Returns JSON with generated SQL, results, summary and column names.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from ...dependencies import get_current_user, User
from ...agent.graph import get_query_graph
from ...models.response_models import QueryResponseModel

router = APIRouter()

class QueryRequestModel(BaseModel):
    query: str
    database: str | None = None
    session_id: str

@router.post("/query", response_model=QueryResponseModel)
async def query_endpoint(request: QueryRequestModel, user: User = Depends(get_current_user)):
    # Run the LangGraph state graph
    try:
        graph = get_query_graph()
        # Initial state
        inputs = {
            "user_query": request.query,
            "session_id": request.session_id,
            "user": user,
        }
        result = await graph.ainvoke(inputs)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

    return QueryResponseModel(
        sql=result.get("generated_sql"),
        results=result.get("execution_result", []),
        summary=result.get("summary"),
        columns=result.get("columns", []),
    )
