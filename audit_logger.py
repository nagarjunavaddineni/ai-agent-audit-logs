import json
import os
import uuid

from datetime import datetime, timezone


LOG_FOLDER = "logs"
LOG_FILE = "logs/audit_logs.jsonl"


os.makedirs(
    LOG_FOLDER,
    exist_ok=True
)


def create_trace_id():

    return str(uuid.uuid4())


def write_audit_log(
    trace_id,
    event_type,
    details
):

    log_event = {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "trace_id": trace_id,
        "event_type": event_type,
        "details": details
    }

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            json.dumps(log_event)
            + "\n"
        )