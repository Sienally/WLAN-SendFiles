import fastapi
from fastapi import File, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.exceptions import HTTPException
from fastapi.staticfiles import StaticFiles
import uvicorn
import subprocess
import os
import re
from typing import List
import exception.exception_sign as exception_sign
import aiofiles




# 检查文件是否都存在
if not os.path.exists("./files"):
    os.mkdir("files")



def checkout_ip():
    ip_info = subprocess.run(
        ["route", "print", "-4"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="gbk",
        errors="replace"
    )
    pattern = re.compile(r"0\.0\.0\.0\s+0\.0\.0\.0\s+[\d.]+\s+([\d.]+)")
    match = pattern.findall(ip_info.stdout)
    if match:
        match.reverse()
        print("服务端IP(请先挨个ping通尝试): ", match)
    else:
        print("IP获取失败")







app = fastapi.FastAPI()


# 全局注册异常
exception_sign.signUpExcetion(app)

# 挂载静态资源
app.mount("/page", StaticFiles(directory="./page"), name="page")





@app.get("/")
async def root():
    async with aiofiles.open("./page/home.html", "r", encoding="utf-8")as f:
        html = await f.read()
    return HTMLResponse(html)




# HTML专用接口, 获取所有文件
@app.get("/showfiles")
async def showfiles():
    all_files = os.listdir("./files")
    
    if len(all_files) == 0:
        all_files = ["什么也没有"]
        # raise HTTPException(
        #     status_code=404,
        #     detail="什么也没有"
        # )

    a_lst = []
    for file_name in all_files:
        file_href = file_name.replace("+", "YZA1").replace("&", "YZA2").replace("?", "YZA3")
        a_lst.append({
            "file_href": file_href,
            "file_name": file_name
        })
    
    return a_lst


# HTML专用接口, 下载文件
@app.get("/download")
async def download_file(kw: str):
    kw = kw.replace("YZA1", "+").replace("YZA2", "&").replace("YZA3", "?")
    return FileResponse(
        f"./files/{kw}",
        filename=kw
    )






# 上传
save_dir = "./upload"
if not os.path.exists(save_dir):
    os.mkdir(save_dir)


@app.post("/upload")
async def upload_file(files: List[UploadFile]):
    for file in files:
        if "/" in file.filename or "\\" in file.filename:
            raise HTTPException(status_code=500, detail="上传文件不允许包含'/'符号")

        save_path = os.path.join(save_dir, file.filename)
        with open(save_path, "wb")as f:
            while True:
                chunk = await file.read(1024*1024)  # 100MB的读取速度
                if not chunk:
                    break
                f.write(chunk)
    
    return {"info": "上传成功！"}







if __name__ == "__main__":

    checkout_ip()
    uvicorn.run(app, host="0.0.0.0", port=80)