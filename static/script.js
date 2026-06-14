async function sendMessage() {

    let input = document.getElementById("message");
    let msg = input.value;

    if(msg.trim() === "") return;

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `
        <div class="user-message">
            ${msg}
        </div>
    `;

    const response = await fetch('/chat', {
        method:'POST',
        headers:{
            'Content-Type':'application/json'
        },
        body:JSON.stringify({
            message:msg
        })
    });

    const data = await response.json();

    chatBox.innerHTML += `
        <div class="bot-message">
            ${data.response}
        </div>
    `;

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;
}