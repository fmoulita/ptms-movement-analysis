// Wait for pywebview to be ready
window.addEventListener('pywebviewready', function() {
    console.log('PyWebView is ready!');
    console.log('Available API methods:', Object.keys(window.pywebview.api));
});

async function selectRawPTMS() {
    const statusDiv = document.getElementById('status');
    const btn = event.target;
    
    btn.disabled = true;
    btn.textContent = '⏳ Processing...';
    statusDiv.textContent = 'Opening folder picker...';
    statusDiv.className = 'status info';
    
    try {
        // Wait a bit for API to be ready
        await new Promise(resolve => setTimeout(resolve, 100));
        
        // Check if API exists
        if (!window.pywebview || !window.pywebview.api) {
            throw new Error('PyWebView API not available. Please restart the application.');
        }
        
        console.log('Available methods:', Object.keys(window.pywebview.api));
        
        // Call the method
        const result = await window.pywebview.api.select_raw_ptms();
        
        console.log('Result:', result);
        
        if (result) {
            statusDiv.textContent = `✓ ${result}`;
            statusDiv.className = 'status success';
        } else {
            statusDiv.textContent = 'No folder selected';
            statusDiv.className = 'status warning';
        }
    } catch (error) {
        statusDiv.textContent = `✗ Error: ${error.message}`;
        statusDiv.className = 'status error';
        console.error('Full error:', error);
    } finally {
        btn.disabled = false;
        btn.textContent = '📁 I have Raw PTMS Data';
    }
}