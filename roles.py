"""
roles.py - who is allowed to do what.

Each role has a list of permissions. A permission is just the name of an action in the menu.
The rules live here and in Role/User (m3_storage.py), NOT in the menu code.
"""
from m3_storage import Role

ROLE_PERMISSIONS = {
    "Procurement Officer": (
        "add_supplier", "register_product", "new_requisition", "add_requisition_item",
        "submit_requisition", "list_requisitions", "stock_report",
    ),
    "Warehouse Keeper": (
        "register_product", "receive_goods", "inspect_arrival", "list_arrivals", "list_requisitions",
        "new_transfer", "process_stock_out", "confirm_transfer", "list_stock_outs", "stock_report",
    ),
    "Sales Officer": (
        "add_customer", "new_sale", "process_stock_out", "list_stock_outs", "stock_report",
    ),
    "Fleet Officer": (
        "add_vehicle", "add_driver", "schedule_delivery", "start_delivery", "complete_delivery",
        "list_deliveries", "list_stock_outs",
    ),
    "Manager": (
        "approve_requisition", "list_requisitions", "list_arrivals", "list_stock_outs",
        "list_deliveries", "stock_report", "business_summary",
    ),
}


def create_roles():
    """Returns {role name: Role}. Role ids are 1, 2, 3 ..."""
    roles = {}
    for number, (name, permissions) in enumerate(ROLE_PERMISSIONS.items(), 1):
        roles[name] = Role(number, name, permissions)
    return roles
