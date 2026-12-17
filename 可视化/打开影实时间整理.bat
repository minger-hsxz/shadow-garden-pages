@echo off
chcp 65001 >nul
cd /d "%~dp0"
if exist "..\index.html" (
  start "" "..\index.html"
) else if exist "影实时间整理.html" (
  start "" "影实时间整理.html"
) else (
  echo 找不到仓库根目录 index.html
  pause
)
