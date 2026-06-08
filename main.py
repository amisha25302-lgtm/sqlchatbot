from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import execute_select_query
from ollama_service import generate_sql
from sql_validator import validate_select_query
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5175", "http://127.0.0.1:5173", "http://127.0.0.1:5175"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

SCHEMA_TEXT = """
Table citizens(id INT PRIMARY KEY AUTO_INCREMENT, full_name VARCHAR(200), date_of_birth DATE, address VARCHAR(300), phone VARCHAR(50), district VARCHAR(100));
Table certificate_applications(id INT PRIMARY KEY AUTO_INCREMENT, citizen_id INT, certificate_type VARCHAR(100), status VARCHAR(100), applied_at DATETIME, approved_at DATETIME, FOREIGN KEY (citizen_id) REFERENCES citizens(id));
Table issued_certificates(id INT PRIMARY KEY AUTO_INCREMENT, application_id INT, issue_date DATE, expiration_date DATE, details VARCHAR(400), FOREIGN KEY (application_id) REFERENCES certificate_applications(id));
"""


class QueryRequest(BaseModel):
    prompt: str


class QueryResponse(BaseModel):
    sql: str
    results: list[dict]


@app.post("/api/query", response_model=QueryResponse)
def handle_query(request: QueryRequest):
    try:
        generated_sql = generate_sql(request.prompt, SCHEMA_TEXT)
        # If the model returned verbose text, try to extract the last SELECT statement
        matches = re.findall(r"(?is)(select\b.*?;)", generated_sql)
        if matches:
            generated_sql = matches[-1].strip()
        validated_sql = validate_select_query(generated_sql)
        results = execute_select_query(validated_sql)
        return {"sql": validated_sql, "results": results}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
