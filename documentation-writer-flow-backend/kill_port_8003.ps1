# Kill process using port 8003
Write-Host "Finding process using port 8003..."

$connections = netstat -ano | Select-String ":8003.*LISTENING"
if ($connections) {
    foreach ($conn in $connections) {
        $parts = $conn.ToString().Trim() -split '\s+'
        $processId = $parts[-1]
        
        Write-Host "Found process using port 8003: PID $processId"
        
        try {
            $process = Get-Process -Id $processId -ErrorAction Stop
            Write-Host "Process: $($process.ProcessName) (PID: $processId)"
            
            Stop-Process -Id $processId -Force
            Write-Host "✅ Stopped process $processId"
        } catch {
            Write-Host "⚠️  Could not stop process $processId : $_"
        }
    }
} else {
    Write-Host "No process found using port 8003"
}

Write-Host "`nPort 8003 should now be free. You can start the server."

