#!/usr/bin/env python3
"""
Automated SkillMatch Deployment to Render
Handles everything: GitHub push, Render deployment
"""

import subprocess
import time
import webbrowser
import sys

class RenderDeployer:
    def __init__(self, github_user="rajat-dubey-git", repo_name="skillmatch-phase1"):
        self.github_user = github_user
        self.repo_name = repo_name
        self.github_url = f"https://github.com/{github_user}/{repo_name}"
        self.github_repo_url = f"{self.github_url}.git"
        
    def log(self, message, level="INFO"):
        """Log with timestamp"""
        print(f"[{level}] {message}")
    
    def run_command(self, cmd, description=""):
        """Run shell command"""
        self.log(f"Running: {description}" if description else cmd)
        try:
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode == 0:
                self.log(f"✅ {description or 'Command'} successful", "SUCCESS")
                return True, result.stdout.strip()
            else:
                self.log(f"❌ {description or 'Command'} failed", "ERROR")
                self.log(f"Error: {result.stderr}", "ERROR")
                return False, result.stderr
        except subprocess.TimeoutExpired:
            self.log(f"❌ Command timed out", "ERROR")
            return False, "Timeout"
        except Exception as e:
            self.log(f"❌ Exception: {str(e)}", "ERROR")
            return False, str(e)
    
    def check_git_remote(self):
        """Check if remote already exists"""
        success, output = self.run_command(
            "git remote -v",
            "Checking git remote"
        )
        if success and "origin" in output:
            self.log("Git remote already configured", "INFO")
            return True
        return False
    
    def setup_git_remote(self):
        """Setup git remote to GitHub"""
        self.log("\n📦 Setting up Git remote...", "INFO")
        
        # Remove existing remote if any
        self.run_command("git remote remove origin 2>nul || true", "Remove old remote")
        
        # Add new remote
        success, _ = self.run_command(
            f'git remote add origin "{self.github_repo_url}"',
            "Add GitHub remote"
        )
        return success
    
    def push_to_github(self):
        """Push code to GitHub"""
        self.log("\n📤 Pushing code to GitHub...", "INFO")
        
        success, output = self.run_command(
            "git push -u origin main 2>&1",
            "Push to GitHub"
        )
        
        if not success:
            # Try with master branch
            self.log("Trying master branch...", "INFO")
            success, output = self.run_command(
                "git push -u origin master 2>&1",
                "Push to GitHub (master)"
            )
        
        return success
    
    def display_render_instructions(self):
        """Show Render deployment instructions"""
        print("\n" + "="*70)
        print("🚀 READY TO DEPLOY ON RENDER!")
        print("="*70)
        
        print(f"""
✅ Your code is now on GitHub:
   {self.github_url}

📋 NEXT STEPS - Deploy on Render:

1️⃣  Go to: https://render.com
2️⃣  Click "Get Started" (Free)
3️⃣  Sign in with GitHub
4️⃣  Authorize Render to access your repos

5️⃣  DEPLOY BACKEND:
    - Click "+ New" → "Web Service"
    - Select: {self.repo_name}
    - Name: skillmatch-api
    - Environment: Python 3
    - Build: pip install -r backend/requirements.txt
    - Start: gunicorn -w 4 -b 0.0.0.0:$PORT --timeout 120 backend.app:app
    - Plan: Free
    - Create Web Service

6️⃣  DEPLOY FRONTEND:
    - Click "+ New" → "Static Site"
    - Select: {self.repo_name}
    - Name: skillmatch-frontend
    - Build: cd frontend && npm install && npm run build
    - Directory: frontend/build
    - Create Static Site

⏱️  Wait 5-10 minutes for deployment to complete

🌐 YOUR LIVE URLS:
   Frontend: https://skillmatch-frontend.onrender.com
   Backend:  https://skillmatch-api.onrender.com

📖 Full guide: See RENDER_DEPLOYMENT_GUIDE.md
""")
        
        print("="*70)
        print("\n🔗 Opening Render in browser...")
        print("Ready? Press Enter to open Render dashboard...")
        input()
        
        webbrowser.open("https://render.com")
    
    def deploy(self):
        """Execute full deployment"""
        print("\n" + "="*70)
        print("🚀 SKILLMATCH - AUTOMATED RENDER DEPLOYMENT")
        print("="*70)
        
        # Check prerequisites
        self.log("\n✅ Prerequisites check:", "INFO")
        self.log(f"   GitHub User: {self.github_user}", "INFO")
        self.log(f"   Repository: {self.repo_name}", "INFO")
        self.log(f"   GitHub URL: {self.github_url}", "INFO")
        
        # Setup git remote
        if not self.setup_git_remote():
            self.log("❌ Failed to setup git remote", "ERROR")
            return False
        
        # Push to GitHub
        self.log("\n⏳ This may take a minute or two...", "INFO")
        if not self.push_to_github():
            self.log("❌ Failed to push to GitHub", "ERROR")
            print("\n⚠️  GitHub push failed. Possible reasons:")
            print("   1. Repository doesn't exist on GitHub")
            print("   2. Not authenticated with GitHub")
            print("   3. Network connection issue")
            print("\n📝 Solution: Create repo on GitHub first!")
            print(f"   Go to: https://github.com/new")
            print(f"   Name: {self.repo_name}")
            print(f"   Make it PUBLIC")
            print(f"   Then run this script again")
            return False
        
        # Success!
        self.log("✅ Code pushed to GitHub successfully!", "SUCCESS")
        
        # Show Render instructions
        self.display_render_instructions()
        
        return True


def main():
    """Main entry point"""
    deployer = RenderDeployer(
        github_user="rajat-dubey-git",
        repo_name="skillmatch-phase1"
    )
    
    success = deployer.deploy()
    
    if success:
        print("\n✅ Deployment preparation complete!")
        print("🔗 Go to https://render.com to complete the deployment")
        sys.exit(0)
    else:
        print("\n❌ Deployment preparation failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
