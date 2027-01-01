from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from app.models import (
    create_work_order,
    get_all_work_orders,
    get_work_order_by_id,
    update_work_order_status,
    reassign_technician
)
from app.schemas import WorkOrderCreate, WorkOrderResponse, WorkOrderStatusUpdate, WorkOrderReassignment, WorkOrderSummaryResponse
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
            "details": jsonable_encoder(exc.errors())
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
def update_work_order_status_endpoint(work_order_id: int, status: WorkOrderStatusUpdate):
    work_order = get_work_order_by_id(work_order_id)
    
    if work_order is None:
        raise HTTPException(
            status_code=404,
            detail="Work order not found"
        )
        
    if work_order["status"] == status.status:
        raise HTTPException(
            status_code=409,
            detail="Work order already has the specified status"
        )
    
    if work_order["status"] == "Completed":
        raise HTTPException(
            status_code=409,
            detail="Cannot update the status of a completed work order"
        )

    updated = update_work_order_status(
        work_order, status.status
    )

    return updated

@app.post("/work-orders/{work_order_id}/summarize",response_model = WorkOrderSummaryResponse)
def create_work_order_summary_endpoint(work_order_id : int):
    work_order = get_work_order_by_id(work_order_id)
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    return {"summary": summarize_description(work_order["description"])}

@app.patch("/work-orders/{work_order_id}/reassign", response_model=WorkOrderResponse)
def reassign_technician_endpoint(work_order_id: int, reassignment: WorkOrderReassignment):
    work_order = get_work_order_by_id(work_order_id)
    
    if work_order is None:
        raise HTTPException(
            status_code=404,
            detail="Work order not found"
        )
    
    if work_order["status"] == "Completed":
        raise HTTPException(
            status_code=409,
            detail="Cannot reassign a completed work order"
        )
            
    if work_order["assigned_to"] == reassignment.assigned_to:
        raise HTTPException(
            status_code=409,
            detail="Technician is already assigned to this work order"
        )

    reassigned = reassign_technician(
        work_order, reassignment.assigned_to
    )

    return reassigned