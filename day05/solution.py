def _is_empty(value):
    if value is None:
        return True
    if isinstance(value, str) and not value.strip():
        return True
    if isinstance(value, (list, dict, tuple, set)) and len(value) == 0:
        return True
    return False


def is_valid(ticket, contract):
    for field in contract.get("required", []):
        if field not in ticket or _is_empty(ticket[field]):
            return False
    if ticket.get("category") not in contract.get("category", []):
        return False
    if ticket.get("priority") not in contract.get("priority", []):
        return False
    return True


def validate_tickets(tickets, contract):
    valid_ids = []
    quarantined_ids = []
    for ticket in tickets:
        ticket_id = ticket.get("id")
        if _is_empty(ticket_id):
            quarantined_ids.append("<no-id>")
        elif is_valid(ticket, contract):
            valid_ids.append(ticket_id)
        else:
            quarantined_ids.append(ticket_id)
    return (sorted(valid_ids), sorted(quarantined_ids))
