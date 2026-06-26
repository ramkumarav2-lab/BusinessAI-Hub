from fastapi.responses import JSONResponse


def success(data=None, message="Success"):

    return JSONResponse(
        status_code=200,
        content={
            "success": True,
            "message": message,
            "data": data
        }
    )


def error(message="Something went wrong", status_code=400):

    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "message": message
        }
    )