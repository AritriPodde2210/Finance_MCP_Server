# 1️⃣ Navigate to your project folder
cd C:\Finance_mcp

# 2️⃣ Initialize git
git init

# 3️⃣ Create a basic README.md
echo "# AI Finance Dashboard (MCP + Groq)" > README.md
echo "This project is a dynamic AI-powered finance dashboard using FastMCP and Groq API." >> README.md
echo "" >> README.md
echo "## Features" >> README.md
echo "- Fetch latest finance news for any company, stock, or topic" >> README.md
echo "- Get latest stock prices" >> README.md
echo "- View company profiles" >> README.md
echo "- Streamlit dashboard UI" >> README.md

# 4️⃣ Add all files to Git
git add .

# 5️⃣ Commit files
git commit -m "Initial commit - AI Finance Dashboard"

# 6️⃣ Add GitHub remote 
git remote add origin https://github.com/AritriPodder2210/Finance_MCP_Server.git

# 7️⃣ Set main branch
git branch -M main

# 8️⃣ Push to GitHub
git push -u origin main
