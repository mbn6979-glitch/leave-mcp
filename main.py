from mcp.server.fastmcp import FastMCP
from datetime import datetime

# Create an MCP server
mcp = FastMCP("Leave Management Demo")

# In-memory storage for leave requests
leave_requests = []

# Add a tool to apply for leave
@mcp.tool()
def apply_leave(name: str, start_date: str, end_date: str, reason: str) -> str:
    """Submit a leave request"""
    request = {
        "name": name,
        "start_date": start_date,
        "end_date": end_date,
        "reason": reason,
        "status": "Pending",
        "applied_at": datetime.now().isoformat()
    }
    leave_requests.append(request)
    return f"Leave applied for {name} from {start_date} to {end_date}. Status: Pending."

# Add a tool to view all leave requests
@mcp.tool()
def list_leaves() -> list:
    """List all leave requests"""
    return leave_requests
@mcp.tool()
def count_leave_requests() ->list:
    """count no elements in leave requests"""
    return len(leave_requests)



# Add a resource to view a specific employee’s leaves
@mcp.resource("leave://{name}")
def view_leave(name: str) -> str:
    """Show all leaves for an employee"""
    user_leaves = [r for r in leave_requests if r["name"].lower() == name.lower()]
    if not user_leaves:
        return f"No leaves found for {name}."
    summary = "\n".join(
        [f"From {r['start_date']} to {r['end_date']} ({r['status']}) - {r['reason']}" for r in user_leaves]
    )
    return f"Leave records for {name}:\n{summary}"

# Add a prompt to generate approval/rejection messages
@mcp.prompt()
def approval_message(name: str, decision: str = "approved") -> str:
    """Generate a notification prompt for leave decisions"""
    if decision.lower() == "approved":
        return f"Please write an email informing {name} that their leave has been approved."
    else:
        return f"Please write an email informing {name} that their leave has been rejected."

print("Simple Leave Management Server running with FastMCP")
