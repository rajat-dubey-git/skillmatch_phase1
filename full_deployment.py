#!/usr/bin/env python3
"""
Create GitHub Repository and Deploy SkillMatch
to Render with step-by-step instructions
"""

import subprocess
import webbrowser
import time
import sys

class GitHubRenderDeployer:
    def __init__(self):
        self.github_user = "rajat-dubey-git"
        self.repo_name = "skillmatch-phase1"
        self.repo_url = f"https://github.com/{self.github_user}/{self.repo_name}"
        self.token = None
        
    def log(self, msg, level="INFO"):
        """Log message"""
        print(f"[{level}] {msg}")
    
    def create_github_repo(self):
        """
        Guide user to create GitHub repo manually
        (Since we don't have their GitHub token)
        """
        self.log("\n📝 CREATING GITHUB REPOSITORY", "INFO")
        print("""
To create the GitHub repository, visit:
https://github.com/new

Fill in these details:
  Repository name: skillmatch-phase1
  Description: AI-powered job matching platform
  Public: YES (required for free Render deployment)
  
Then click "Create repository"

After creating, come back to this script.
""")
        
        print("Press ENTER once you've created the repository on GitHub...")
        input()
        
        return True
    
    def setup_and_push_code(self):
        """Setup git remote and push code"""
        self.log("\n📤 PUSHING CODE TO GITHUB", "INFO")
        
        commands = [
            (f'git remote add origin https://github.com/{self.github_user}/{self.repo_name}.git', "Add GitHub remote"),
            ('git branch -M main', "Rename branch to main"),
            ('git push -u origin main 2>&1', "Push to GitHub"),
        ]
        
        for cmd, desc in commands:
            self.log(f"Running: {desc}...")
            try:
                result = subprocess.run(
                    cmd,
                    shell=True,
                    capture_output=True,
                    text=True,
                    timeout=60
                )
                
                if result.returncode != 0:
                    # Try alternative commands
                    if "master" in result.stderr:
                        self.log("Trying master branch instead...", "INFO")
                        result = subprocess.run(
                            'git push -u origin master 2>&1',
                            shell=True,
                            capture_output=True,
                            text=True,
                            timeout=60
                        )
                
                if result.returncode == 0:
                    self.log(f"✅ {desc} - Success", "SUCCESS")
                else:
                    if "already exists" in result.stderr:
                        self.log(f"✅ {desc} - Already done", "SUCCESS")
                    else:
                        self.log(f"❌ {desc} - Failed", "ERROR")
                        self.log(f"Error: {result.stderr}", "ERROR")
                        return False
                        
            except Exception as e:
                self.log(f"❌ Error: {str(e)}", "ERROR")
                return False
        
        return True
    
    def show_render_instructions(self):
        """Display Render deployment instructions"""
        print("\n" + "="*70)
        print("✅ CODE PUSHED TO GITHUB!")
        print("="*70)
        
        print(f"""
Your code is now at:
{self.repo_url}

🚀 DEPLOY ON RENDER - FOLLOW THESE STEPS:

1. Go to: https://render.com
2. Click "Get Started" (completely FREE)
3. Sign up/Login with GitHub
4. Authorize Render to access your repositories

5. DEPLOY BACKEND API:
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   • Click: "+ New" → "Web Service"
   • Select repo: {self.repo_name}
   • Name: skillmatch-api
   • Environment: Python 3
   
   Build Command:
   pip install -r backend/requirements.txt
   
   Start Command:
   gunicorn -w 4 -b 0.0.0.0:$PORT --timeout 120 backend.app:app
   
   • Plan: Free (selected by default)
   • Click: "Create Web Service"
   
   ⏳ Wait 3-5 minutes for backend to deploy

6. DEPLOY FRONTEND WEBSITE:
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   • Click: "+ New" → "Static Site"
   • Select repo: {self.repo_name}
   • Name: skillmatch-frontend
   
   Build Command:
   cd frontend && npm install && npm run build
   
   Publish Directory: frontend/build
   
   • Plan: Free (selected by default)
   • Click: "Create Static Site"
   
   ⏳ Wait 2-3 minutes for frontend to deploy

🎉 AFTER DEPLOYMENT COMPLETES:

Your app will be LIVE at:

Frontend (Website):  https://skillmatch-frontend.onrender.com
Backend (API):       https://skillmatch-api.onrender.com

✅ Works on ANY device: phones, tablets, computers!
✅ Completely FREE
✅ HTTPS automatically enabled
✅ Can be accessed from anywhere

📱 TEST YOUR APP:
   1. Open: https://skillmatch-frontend.onrender.com
   2. Create student account
   3. Upload resume
   4. Search jobs
   5. Apply for jobs
   6. Check recruiter dashboard
   7. Test admin features

⚠️  NOTE: First request after 15+ min of inactivity 
    takes 30+ seconds (normal for free tier).
    After that, responses are fast!

📖 For detailed instructions, see: RENDER_DEPLOYMENT_GUIDE.md
""")
        
        print("="*70)
        print("\n🔗 Opening Render.com in your browser...")
        time.sleep(2)
        webbrowser.open("https://render.com")
        
        print("\n✅ Ready to deploy? Go to https://render.com and follow the steps above!")
    
    def deploy(self):
        """Main deployment flow"""
        print("\n" + "="*70)
        print("🚀 SKILLMATCH - DEPLOYMENT SETUP")
        print("="*70)
        print(f"\nGitHub User: {self.github_user}")
        print(f"Repository: {self.repo_name}")
        print(f"URL: {self.repo_url}\n")
        
        # Step 1: Create GitHub repo
        if not self.create_github_repo():
            return False
        
        # Step 2: Push code
        if not self.setup_and_push_code():
            print("\n❌ Failed to push code to GitHub")
            print("Make sure:")
            print("  1. Repository exists at: https://github.com/new")
            print("  2. It's set to PUBLIC")
            print("  3. Your GitHub account is authenticated")
            return False
        
        # Step 3: Show Render instructions
        self.show_render_instructions()
        
        return True


def main():
    deployer = GitHubRenderDeployer()
    success = deployer.deploy()
    
    if success:
        print("\n✅ Deployment setup complete!")
        print("🌐 Go to https://render.com to complete the deployment")
        sys.exit(0)
    else:
        print("\n❌ Setup failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
