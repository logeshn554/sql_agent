"""TypedDict defining the LangGraph state for the SQL analytics agent."""

from typing import TypedDict, Optional, List, Any

class AgentState(TypedDict, total=False):
    user_query: str
    intent: Optional[str]
    schema_context: Optional[str]
    generated_sql: Optional[str]
    validation_passed: bool
    execution_result: Optional[List[Any]]
    execution_error: Optional[str]
    retry_count: int
    summary: Optional[str]
    session_id: str
    user: Any  # Will hold User model
    columns: Optional[List[str]]
    # internal fields used by LangGraph
    input: dict
