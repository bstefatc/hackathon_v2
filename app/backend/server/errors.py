"""Every error leaves as {"detail": "<message for people>", "code": "<UPPER_SNAKE>"}."""
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger("server")


class AppError(Exception):
    def __init__(self, status: int, code: str, detail: str):
        super().__init__(code)
        self.status = status
        self.code = code
        self.detail = detail


def not_found(code: str, what: str) -> AppError:
    return AppError(404, code, "No such %s." % what)


def forbidden() -> AppError:
    return AppError(403, "FORBIDDEN_ROLE", "Your role cannot do this.")


def conflict(code: str, detail: str) -> AppError:
    return AppError(409, code, detail)


def invalid(code: str, detail: str) -> AppError:
    return AppError(422, code, detail)


def _body(status: int, code: str, detail: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"detail": detail, "code": code})


_HTTP_CODES = {
    401: ("UNAUTHENTICATED", "Pick a role first."),
    403: ("FORBIDDEN_ROLE", "Your role cannot do this."),
    404: ("NOT_FOUND", "No such page."),
    405: ("METHOD_NOT_ALLOWED", "That is not allowed here."),
}


def install_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def _app_error(_request: Request, exc: AppError):
        return _body(exc.status, exc.code, exc.detail)

    @app.exception_handler(RequestValidationError)
    async def _validation(_request: Request, exc: RequestValidationError):
        first = exc.errors()[0] if exc.errors() else {}
        where = ".".join(str(p) for p in first.get("loc", ()) if p != "body")
        detail = "Invalid input" + (" (%s)." % where if where else ".")
        return _body(422, "VALIDATION_ERROR", detail)

    @app.exception_handler(StarletteHTTPException)
    async def _http(_request: Request, exc: StarletteHTTPException):
        code, detail = _HTTP_CODES.get(exc.status_code, ("HTTP_ERROR", "The request failed."))
        return _body(exc.status_code, code, detail)

    @app.exception_handler(Exception)
    async def _unhandled(_request: Request, exc: Exception):
        # Type and traceback only: never the token, the body or the client address (R1-29).
        logger.error("unhandled error: %s", type(exc).__name__, exc_info=exc)
        return _body(500, "INTERNAL_ERROR", "Something went wrong.")
