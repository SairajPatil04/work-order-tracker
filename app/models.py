from datetime import datetime, timezone

from app.schemas import WorkOrderCreate, WorkOrderStatus
work_orders = {}

next_id = 1

def create_work_order(work_order_data: WorkOrderCreate):
    global next_id
    
    time = datetime.now(timezone.utc)
    
    work_order = {
        "id": next_id,
        "title": work_order_data.title,
        "description": work_order_data.description,
        "assigned_to": work_order_data.assigned_to,
        "status": work_order_data.status,
        "priority": work_order_data.priority,
        "created_at": time,
        "updated_at": time
    }
    work_orders[next_id] = work_order
    next_id += 1
    return work_order

def get_all_work_orders():
    return list(work_orders.values())

def get_work_order_by_id(work_order_id: int):
    work_order = work_orders.get(work_order_id, None)
    return work_order

def update_work_order_status(work_order_id: int, status: WorkOrderStatus):
    work_order = work_orders.get(work_order_id, None)
    if work_order is None:
        return None
    work_order["status"] = status
    work_order["updated_at"] = datetime.now(timezone.utc)
    return work_order

def reassign_technician(work_order_id: int, technician: str):
    work_order = work_orders.get(work_order_id, None)
    if work_order is None:
        return None
    work_order["assigned_to"] = technician
    work_order["updated_at"] = datetime.now(timezone.utc)
    return work_order
