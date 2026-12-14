// 分发文件
async function getFiles(){
    const res = await fetch("/showfiles");
    const files = await res.json();
    const box = document.getElementById("box");
    for(const file of files) {
        const a = document.createElement("a");
        a.href = `/download?kw=${file.file_href}`;
        a.innerText = file.file_name;
        box.appendChild(a);
    }
}



// 上传文件
function submitFile(){
    const inp = document.getElementsByTagName("input")[0];
    const butt = document.getElementsByTagName("button")[0];
    const fileName = document.getElementById("fileName");
    inp.onchange = () => {
        if(inp.files.length){
            for(const file of inp.files){
                const span = document.createElement("span");
                span.innerText = file.name;
                fileName.appendChild(span);
            }
            butt.style.cursor="pointer";
        }
    }

    const label = document.getElementsByTagName("label")[0];
    const tip = document.getElementById("tip");
    butt.onclick = () => {
        if(inp.files.length){
            label.style.display="none";
            butt.style.display="none";
            tip.style.fontSize="30px";
            tip.innerText="上传中...";
        }
    }
}




function main(){
    getFiles();
    submitFile();
}




window.onload = main();