Write-Host "Cleaning repository for final ZIP submission..." -ForegroundColor Cyan

# Define directories to remove
$directoriesToRemove = @(
    "frontend/node_modules",
    "frontend/dist",
    "backend/.venv",
    "backend/.pytest_cache",
    ".pytest_cache",
    "__pycache__"
)

# Remove Directories
foreach ($dir in $directoriesToRemove) {
    if (Test-Path $dir) {
        Remove-Item -Recurse -Force $dir
        Write-Host "Removed $dir" -ForegroundColor Green
    }
}

# Recursively remove __pycache__ folders anywhere in backend
Get-ChildItem -Path backend -Filter "__pycache__" -Recurse -Directory | Remove-Item -Recurse -Force
Write-Host "Removed all __pycache__ instances" -ForegroundColor Green

# Remove specific file types
$extensions = @("*.db", "*.pyc", "*.sqlite3")
foreach ($ext in $extensions) {
    Get-ChildItem -Path . -Filter $ext -Recurse -File | Remove-Item -Force
    Write-Host "Removed $ext files" -ForegroundColor Green
}

Write-Host "Cleanup complete! The repository is now clean and ready to be ZIPped." -ForegroundColor Yellow
