@echo off
echo ==========================================
echo   Web Scraper Summarizer - Push to GitHub
echo ==========================================
echo.
set /p TOKEN=Paste your GitHub token and press Enter: 
echo.
echo Step 1: Creating GitHub repository...
curl -s -X POST https://api.github.com/user/repos ^
  -H "Authorization: token %TOKEN%" ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"web-scraper-summarizer\",\"description\":\"Web scraper and AI summarizer - paste any URL and get instant AI summary using BeautifulSoup and GPT-4\",\"private\":false}" > nul
echo Done!
echo.
echo Step 2: Pushing code to GitHub...
git remote remove origin 2>nul
git remote add origin https://%TOKEN%@github.com/pramod019g-oss/web-scraper-summarizer.git
git push -u origin main
echo.
echo ==========================================
echo   SUCCESS! Your repo is live at:
echo   https://github.com/pramod019g-oss/web-scraper-summarizer
echo ==========================================
pause
