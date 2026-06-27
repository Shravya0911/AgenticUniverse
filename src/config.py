import os


class Settings:
    # ------------------------------------------------------------------
    # Database
    # ------------------------------------------------------------------
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://postgres:postgres@localhost:5432/voicebot",
    )

    REDIS_URL = os.getenv(
        "REDIS_URL",
        "redis://localhost:6379/0",
    )

    CELERY_BROKER_URL = os.getenv(
        "CELERY_BROKER_URL",
        "redis://localhost:6379/1",
    )

    CELERY_RESULT_BACKEND = os.getenv(
        "CELERY_RESULT_BACKEND",
        "redis://localhost:6379/2",
    )

    # ------------------------------------------------------------------
    # LLM
    # ------------------------------------------------------------------

    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o")
    LLM_API_KEY = os.getenv("LLM_API_KEY", "mock-key")

    # Global Provider Limits
    LLM_REQUESTS_PER_MINUTE = int(
        os.getenv("LLM_REQUESTS_PER_MINUTE", "500")
    )

    LLM_TOKENS_PER_MINUTE = int(
        os.getenv("LLM_TOKENS_PER_MINUTE", "90000")
    )

    LLM_AVG_TOKENS_PER_CALL = int(
        os.getenv("LLM_AVG_TOKENS_PER_CALL", "1500")
    )

    # ------------------------------------------------------------------
    # Scheduler
    # ------------------------------------------------------------------

    HIGH_PRIORITY_WEIGHT = 3
    NORMAL_PRIORITY_WEIGHT = 2
    LOW_PRIORITY_WEIGHT = 1

    MAX_QUEUE_SIZE = int(
        os.getenv("MAX_QUEUE_SIZE", "100000")
    )

    SCHEDULER_INTERVAL = int(
        os.getenv("SCHEDULER_INTERVAL", "1")
    )

    # ------------------------------------------------------------------
    # Customer Token Budget
    # ------------------------------------------------------------------

    DEFAULT_CUSTOMER_TPM = int(
        os.getenv("DEFAULT_CUSTOMER_TPM", "5000")
    )

    DEFAULT_CUSTOMER_RPM = int(
        os.getenv("DEFAULT_CUSTOMER_RPM", "50")
    )

    UNUSED_CAPACITY_POOL = True

    # ------------------------------------------------------------------
    # Recording Poller
    # ------------------------------------------------------------------

    RECORDING_INITIAL_DELAY = 5

    RECORDING_MAX_RETRIES = 8

    RECORDING_BACKOFF_FACTOR = 2

    RECORDING_MAX_DELAY = 300

    S3_BUCKET = os.getenv(
        "S3_BUCKET",
        "voicebot-recordings",
    )

    # ------------------------------------------------------------------
    # Retry Policy
    # ------------------------------------------------------------------

    POSTCALL_MAX_RETRIES = 8

    POSTCALL_INITIAL_BACKOFF = 5

    POSTCALL_MAX_BACKOFF = 300

    # ------------------------------------------------------------------
    # Durable Queue
    # ------------------------------------------------------------------

    TASK_VISIBILITY_TIMEOUT = 900

    DEAD_LETTER_QUEUE = "dead_letter"

    # ------------------------------------------------------------------
    # Circuit Breaker
    # ------------------------------------------------------------------

    UTILIZATION_WARNING = 0.70

    UTILIZATION_HIGH = 0.85

    UTILIZATION_CRITICAL = 0.95

    ENABLE_GRADUAL_BACKPRESSURE = True

    # ------------------------------------------------------------------
    # Audit Logging
    # ------------------------------------------------------------------

    ENABLE_AUDIT_LOGGING = True

    AUDIT_LOG_TABLE = "audit_events"

    LOG_PII = False


settings = Settings()