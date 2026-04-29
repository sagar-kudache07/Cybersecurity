document.getElementById('urlForm').addEventListener('submit', function(e) {
    const btn = document.getElementById('checkBtn');
    const originalText = btn.textContent;
    btn.textContent = 'Checking...';
    btn.disabled = true;

    // Re-enable after a short delay (since it's a form submit, but for UX)
    setTimeout(() => {
        btn.textContent = originalText;
        btn.disabled = false;
    }, 1000);
});

document.getElementById('urlInput').addEventListener('input', function() {
    const url = this.value;
    if (url && !url.startsWith('http://') && !url.startsWith('https://')) {
        this.setCustomValidity('URL must start with http:// or https://');
    } else {
        this.setCustomValidity('');
    }
});