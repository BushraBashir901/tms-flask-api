# Helpers
def validate_register(data):
    if not data:
        return "Request body is missing"

    if not data.get("email"):
        return "Email is required"

    if not data.get("password"):
        return "Password is required"

    if len(data["password"]) < 6:
        return "Password must be at least 6 characters"

    return None

def validate_login(data):
    if not data:
        return "Request body is missing"

    if not data.get("email"):
        return "Email is required"

    if not data.get("password"):
        return "Password is required"

    return None

def validate_task(data):
    if not data:
        return "Request body is missing"

    if not data.get("title"):
        return "Task title is required"

    status = data.get("status")
    if status and status not in ["pending", "in-progress", "completed"]:
        return "Invalid task status"

    priority = data.get("priority")
    if priority and priority not in ["low", "medium", "high"]:
        return "Invalid priority"

    return None

def validate_category(data):
    if not data:
        return "Request body is missing"

    if not data.get("name"):
        return "Category name is required"

    return None
