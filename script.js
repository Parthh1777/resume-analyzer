async function upload() {
    const fileInput = document.getElementById("fileInput");
    const file = fileInput.files[0];

    if (!file) {
        alert("Upload a file first!");
        return;
    }

    const formData = new FormData();
    formData.append("resume", file);

    const res = await fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        body: formData
    });

    const data = await res.json();

    document.getElementById("result").innerHTML = `
        <h3>Score: ${data.score}</h3>
        <p><b>Skills:</b> ${data.skills.join(", ")}</p>
        <p><b>Suggestions:</b> ${data.suggestions.join(", ")}</p>
    `;
}