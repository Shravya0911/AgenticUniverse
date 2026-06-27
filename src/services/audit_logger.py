import logging
import json
from datetime import datetime

logger = logging.getLogger("audit")

def log_event(interaction_id, stage, status, details=None):
    event = {
        "timestamp": datetime.utcnow().isoformat(),
        "interaction_id": interaction_id,
        "stage": stage,
        "status": status,
        "details": details or {}
    }

    logger.info(json.dumps(event))