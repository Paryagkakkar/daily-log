@echo off
setlocal
set GCM_INTERACTIVE=never
set GIT_TERMINAL_PROMPT=0
cd /d "C:\Users\admin\daily-log" || exit /b 1
set LOG=C:\Users\admin\daily-log-sync.log
git pull --rebase --autostash -q origin main >>"%LOG%" 2>&1
git add -A dsa
git diff --cached --quiet && exit /b 0
git commit -q -m "practice: desktop updates" >>"%LOG%" 2>&1
git push -q origin main >>"%LOG%" 2>&1
if errorlevel 1 (
  git pull --rebase --autostash -q origin main >>"%LOG%" 2>&1
  git push -q origin main >>"%LOG%" 2>&1
)
exit /b 0
