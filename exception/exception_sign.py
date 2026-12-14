from fastapi.responses import HTMLResponse
from fastapi import Request
from fastapi.exceptions import HTTPException
import traceback



def HTTP_exception_handler(request: Request, exc: HTTPException):
    return HTMLResponse(f"""
        <style>
            * {{
                padding: 0;
                margin: 0;
            }}
            body {{
                background: darkred;
            }}
            h1 {{
                color: white;
                text-align: center;
                margin: 20px;
            }}
            h2 {{
                color: white;
                text-align: center;
            }}
        </style>
        <h1>业务错误</h1>
        <h2>状态码: {exc.status_code}<h2>
        <h2>错误信息: {exc.detail}</h2>
    """, status_code=500, media_type="text/html")



def genal_exception_handler(request: Request, exc: Exception):
    return HTMLResponse(f"""
            <style>
                * {{
                    padding: 0;
                    margin: 0;
                }}
                body {{
                    background: darkred;
                }}
                h1 {{
                    color: white;
                    text-align: center;
                    margin: 20px;
                }}
                h2 {{
                    color: white;
                    text-align: center;
                }}
            </style>
            <h1>服务器内部错误</h1>
            <h2>状态码: 500<h2>
            <h2>错误信息: {str(exc)}，请联系服务器管理员添加文件</h2>
        """, status_code=500, media_type="text/html")



def signUpExcetion(app):
    app.add_exception_handler(HTTPException, HTTP_exception_handler)
    app.add_exception_handler(Exception, genal_exception_handler)