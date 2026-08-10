from fastapi import FastAPI, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from typing import cast
from Response import StandardResponse

def http_except(app :FastAPI):
    @app.exception_handler(HTTPException)
    def except_error(request: Request, exc: HTTPException):
        if isinstance(exc.detail, dict):
            detail = cast(dict[str, str],exc.detail)
            message = detail["message"]
            error = detail["error"]
        else: 
            message = exc.detail
            error = "Có lỗi xảy ra"
        return JSONResponse(
            status_code=exc.status_code,
            content= StandardResponse(
                statusCode=exc.status_code,
                error=error,
                data=None,
                message=message
            ).model_dump(mode="json")
        )