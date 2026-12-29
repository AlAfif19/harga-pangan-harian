@echo off
rem Dijalankan dari komputer lokal: server Bapanas tidak bisa dihubungi dari runner GitHub.
cd /d "%~dp0"
set GIT_TERMINAL_PROMPT=0
git pull -q --rebase || exit /b 1
python ambil.py || exit /b 1
git add data terbaru.json README.md
git diff --cached --quiet || git commit -q -m "data: harga pangan harian" || exit /b 1
git push -q
