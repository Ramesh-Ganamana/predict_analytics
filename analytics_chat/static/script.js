async function sendQuestion() {
    const question = document.getElementById('question').value;
    const response = await fetch('/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: question })
    });
    const data = await response.json();

    const container = document.getElementById('chat');
    const msg = document.createElement('div');
    msg.textContent = data.response;
    container.appendChild(msg);

    document.getElementById('question').value = '';
}