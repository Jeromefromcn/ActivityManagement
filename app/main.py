from app.core.exception_handlers import register_exception_handlers
from app.core.fastapi_config import init_fastapi
from app.core.logging_config import setup_logging

# logging config
setup_logging()

app = init_fastapi()

# Register the exception handler
register_exception_handlers(app)
