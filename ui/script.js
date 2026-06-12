let isSending = false;

async function recognize() {

    let file = document.getElementById("recImage").files[0];

    let formData = new FormData();
    formData.append("image", file);

    let res = await fetch("http://localhost:5000/recognize", {
        method: "POST",
        body: formData
    });

    let data = await res.json();

    document.getElementById("result").innerText =
        "Name: " + data.name + " | Class: " + data.class;
}

async function addStudent() {

    if (isSending) return;
    isSending = true;

    let name = document.getElementById("name").value;
    let className = document.getElementById("className").value;
    let file = document.getElementById("addImage").files[0];

    if (!file) {
        alert("Select image");
        isSending = false;
        return;
    }

    let formData = new FormData();
    formData.append("name", name);
    formData.append("className", className);
    formData.append("image", file);

    let res = await fetch("http://localhost:5000/add-student", {
        method: "POST",
        body: formData
    });

    let data = await res.json();

    document.getElementById("addResult").innerText =
        "Status: " + data.status;

    isSending = false;
}