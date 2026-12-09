const messages = document.getElementById('messages');
const input = document.getElementById('userInput');
const button = document.querySelector('.user-input button');
function appendMessage(role, message) {
    const node = document.createElement('div');
    node.className = role;
    node.textContent = (role === 'user' ? 'You: ' : 'Shipping assistant: ') + message;
    messages.appendChild(node);
    messages.scrollTop = messages.scrollHeight;
    return node;
}
appendMessage('bot', 'Welcome! Ask about vessel delays, tracking, bookings, documentation, demurrage, detention or cargo release.');
async function sendMessage() {
    const message = input.value.trim();
    if (!message || button.disabled) return;
    appendMessage('user', message);
    input.value = '';
    button.disabled = true;
    try {
        const response = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({message})});
        const data = await response.json();
        if (!response.ok) throw new Error(data.error || 'Request failed');
        const node = appendMessage('bot', data.response);
        const details = document.createElement('details');
        const summary = document.createElement('summary');
        summary.textContent = 'View NLP analysis';
        details.appendChild(summary);
        const analysis = document.createElement('p');
        analysis.textContent = `Intent: ${data.intent}\nSentiment: ${data.sentiment.label} (${(data.sentiment.score*100).toFixed(1)}%)\nTokens: ${data.tokens.join(' | ')}\nPOS: ${data.pos.map(x=>x.join(': ')).join(', ')}\nEntities: ${data.entities.map(x=>x.text+' ('+x.label+')').join(', ') || 'None'}`;
        analysis.style.whiteSpace = 'pre-wrap';
        details.appendChild(analysis);
        node.appendChild(details);
    } catch (error) {
        appendMessage('bot', 'Unable to process your message. Please check the Python server and try again.');
    } finally { button.disabled = false; input.focus(); messages.scrollTop = messages.scrollHeight; }
}
input.addEventListener('keydown', event => {if(event.key === 'Enter') sendMessage();});
