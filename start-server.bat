@echo off
title 生文流水线服务器
echo ========================================
echo   生文流水线 - 本地服务器
echo   访问: http://localhost:8787
echo   关闭此窗口即可停止服务器
echo ========================================
echo.

:restart
echo [%date% %time%] 启动服务器...
"C:\Users\xingrongyin\.workbuddy\binaries\node\versions\22.12.0\node.exe" "C:\Users\xingrongyin\WorkBuddy\2026-06-10-task-5\writing-pipeline\server.js"
echo [%date% %time%] 服务器已停止，3秒后自动重启...
timeout /t 3 /nobreak >nul
goto restart
