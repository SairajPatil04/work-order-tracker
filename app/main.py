from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.models import (
    create_work_order,
    get_all_work_orders,
    get_work_order_by_id,
    update_work_order_status
)
from app.schemas import WorkOrderCreate, WorkOrderResponse, WorkOrderStatusUpdate, WorkOrderSummaryResponse
from app.services import summarize_description



app = FastAPI()
    
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code = exc.status_code,
        content={
            "error": "HTTP_ERROR",
            "message": exc.detail,
            "status_code": exc.status_code
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code = 422,
        content={
            "error": "VALIDATION_ERROR",
            "message": "Invalid input data",
            "status_code": 422,
            "details": exc.errors()
        }
    )

@app.get("/")
def read_root():
    return {"message": "Welcome to the Work Order API!"}

@app.post(
    "/work-orders",
    response_model= WorkOrderResponse,
    status_code=201
)
def create_work_order_endpoint(work_order_data: WorkOrderCreate):
    return create_work_order(work_order_data)

@app.get("/work-orders", response_model=list[WorkOrderResponse])
def get_all_work_orders_endpoint():
    return get_all_work_orders()

@app.get("/work-orders/{work_order_id}", response_model=WorkOrderResponse)
def get_work_order_endpoint(work_order_id: int):
    work_order = get_work_order_by_id(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return work_order

@app.patch("/work-orders/{work_order_id}/status", response_model=WorkOrderResponse)
def update_work_order_endpoint(work_order_id: int, status: WorkOrderStatusUpdate):
    updated = update_work_order_status(
        work_order_id, status.status
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Work order not found"
        )

    return updated

@app.post("/work-orders/{work_order_id}/summarize",response_model = WorkOrderSummaryResponse)
def create_work_order_summary_endpoint(work_order_id : int):
    work_order = get_work_order_by_id(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return {"summary": summarize_description(work_order["description"])}