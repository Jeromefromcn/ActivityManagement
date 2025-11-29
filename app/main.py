from app.core.exception_handlers import register_exception_handlers
from app.core.fastapi_config import init_fastapi
from app.core.logging_config import setup_logging

# to set up the logging function
setup_logging()

# to initialize and config fastapi instance
app = init_fastapi()

# Register the global exception handler
register_exception_handlers(app)
