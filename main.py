import fastapi
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.exceptions import HTTPException
import uvicorn
import subprocess
import os
import re
import exception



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
exception.signUpExcetion(app)



@app.get("/")
async def root():
    all_files = os.listdir("./files")

    if len(all_files) == 0:
        all_files = ["什么也没有"]
        # raise HTTPException(
        #     status_code=404,
        #     detail="什么也没有"
        # )


    a_lst = []
    for file in all_files:
        file_href = file.replace("+", "YZA1").replace("&", "YZA2").replace("?", "YZA3")
        a_lst.append(f"<a href='/download?kw={file_href}'>{file}</a><br>")
    
    a_html = "".join(a_lst)
    html = f"""
        <style>
            * {{
                padding: 0;
                margin: 0;
                box-sizing: border-box;
            }}
            h1 {{
                margin: 30px;
                font-size: 50px;
                text-align: center;
            }}
            #box {{
                display: flex;
                flex-direction: column;
                align-items: center;
                background: lightyellow;
                width: 50%;
                margin: 0 auto;
                padding: 20px 0 20px 0;
                overflow: hidden;
                gap: 10px;
            }}
            #box > h2 {{
                font-size: 30px;
                text-align: center;
            }}
            #line {{
                width: 1000px;
                height: 2px;
                background: black;
                margin-bottom: 30px;
            }}
            #uploadFile {{
                margin: 100px auto 20px auto;
                font-size: 30px;
                text-align: center;
            }}
            form {{
                display: flex;
                flex-direction: column;
                align-items: center;
                margin: 0 auto;
                width: 50%;
                background: lightyellow;
                gap: 10px;
            }}
            label {{
                text-align: center;
                font-size: 20px;
                line-height: 50px;
                width: 100%;
                height: 50px;
                background: red;
            }}
            #fileName {{
                font-size: 20px;
                background: lightblue;
            }}
            button {{
                width: 100px;
                height: 40px;
            }}
        </style>
        <h1>局域网互传页面</h1>
        <div id="box">
            <h2>文件列表<h2>
            <div id="line"></div>
            {a_html}
        </div>

        <h2 id="uploadFile">上传文件</h2>
        <form action="/upload" method="post" enctype="multipart/form-data">
            <label>
                选择文件
                <input type="file" name="file" hidden>
            </label>
            <span id="fileName"></span>
            <span id="tip"></span>
            <button type="submit">上传</button>
        </form>

        <script>
            const inp = document.getElementsByTagName("input")[0];
            inp.onchange = () => {{
                if(inp.files.length){{
                    document.getElementById("fileName").innerText = inp.files[0].name;
                }}
            }}

            const form = document.getElementsByTagName("form")[0];
            const butt = document.getElementsByTagName("button")[0];
            const label = document.getElementsByTagName("label")[0];
            const tip = document.getElementById("tip");
            butt.onclick = () => {{
                label.style.display="none";
                butt.style.display="none";
                tip.style.fontSize="30px";
                tip.innerText="上传中...";
            }}
        </script>
    """
    return HTMLResponse(html)



@app.get("/download")
async def download_file(kw: str):
    kw = kw.replace("YZA1", "+").replace("YZA2", "&").replace("YZA3", "?")
    return FileResponse(
        f"./files/{kw}",
        filename=kw
    )



# 上传
from fastapi import File, UploadFile
save_dir = ("./upload")
if not os.path.exists(save_dir):
    os.mkdir(save_dir)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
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
    import uvicorn

    checkout_ip()
    uvicorn.run(app, host="0.0.0.0", port=80)