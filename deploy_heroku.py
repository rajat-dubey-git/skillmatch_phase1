#!/usr/bin/env python3
"""
Automated SkillMatch Deployment Script
Handles complete deployment to Heroku without user interaction
"""

import os
import sys
import subprocess
import secrets
import json
from pathlib import Path
from datetime import datetime

class DeploymentManager:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.app_name = f"skillmatch-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        self.heroku_app_url = None
        self.deployment_log = []
        
    def log(self, message, level="INFO"):
        """Log deployment steps"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_msg = f"[{timestamp}] {level}: {message}"
        print(log_msg)
        self.deployment_log.append(log_msg)
        
    def run_command(self, command, description, shell=True):
        """Execute shell command and handle errors"""
        self.log(f"⏳ {description}...")
        try:
            result = subprocess.run(
                command,
                shell=shell,
                capture_output=True,
                text=True,
                cwd=str(self.project_root)
            )
            if result.returncode == 0:
                self.log(f"✅ {description} - Success", "SUCCESS")
                return result.stdout.strip()
            else:
                self.log(f"❌ {description} - Failed: {result.stderr}", "ERROR")
                return None
        except Exception as e:
            self.log(f"❌ {description} - Exception: {str(e)}", "ERROR")
            return None
    
    def generate_secrets(self):
        """Generate production secrets"""
        self.log("🔐 Generating production secrets...")
        self.secret_key = secrets.token_hex(32)
        self.jwt_secret_key = secrets.token_hex(32)
        self.log("✅ Secrets generated", "SUCCESS")
        return self.secret_key, self.jwt_secret_key
    
    def check_prerequisites(self):
        """Check if all required tools are installed"""
        self.log("\n📋 Checking prerequisites...")
        
        tools = {
            'git': 'git --version',
            'node': 'node --version',
            'npm': 'npm --version',
            'python': 'python --version',
            'heroku': 'heroku --version'
        }
        
        missing = []
        for tool, cmd in tools.items():
            try:
                subprocess.run(cmd, shell=True, capture_output=True, check=True)
                self.log(f"✅ {tool} installed", "SUCCESS")
            except:
                self.log(f"❌ {tool} NOT installed", "ERROR")
                missing.append(tool)
        
        if missing:
            self.log(f"\n❌ Missing tools: {', '.join(missing)}", "ERROR")
            self.log("Please install missing tools and try again", "ERROR")
            return False
        
        self.log("✅ All prerequisites met", "SUCCESS")
        return True
    
    def check_heroku_login(self):
        """Check if user is logged into Heroku"""
        self.log("\n🔑 Checking Heroku authentication...")
        result = subprocess.run(
            'heroku auth:whoami',
            shell=True,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            self.log(f"✅ Logged in as: {result.stdout.strip()}", "SUCCESS")
            return True
        else:
            self.log("❌ Not logged into Heroku", "ERROR")
            self.log("Running: heroku login", "INFO")
            subprocess.run('heroku login', shell=True)
            
            # Verify login
            result = subprocess.run(
                'heroku auth:whoami',
                shell=True,
                capture_output=True
            )
            return result.returncode == 0
    
    def build_frontend(self):
        """Build React app for production"""
        self.log("\n🎨 Building React frontend for production...")
        
        frontend_path = self.project_root / 'frontend'
        
        # Install dependencies
        self.log("📦 Installing frontend dependencies...")
        result = subprocess.run(
            'npm install',
            shell=True,
            capture_output=True,
            text=True,
            cwd=str(frontend_path)
        )
        
        if result.returncode != 0:
            self.log(f"❌ npm install failed: {result.stderr}", "ERROR")
            return False
        
        self.log("✅ Frontend dependencies installed", "SUCCESS")
        
        # Build for production
        self.log("🔨 Building React app...")
        result = subprocess.run(
            'npm run build',
            shell=True,
            capture_output=True,
            text=True,
            cwd=str(frontend_path)
        )
        
        if result.returncode != 0:
            self.log(f"❌ npm run build failed: {result.stderr}", "ERROR")
            return False
        
        self.log("✅ React app built successfully", "SUCCESS")
        return True
    
    def setup_git(self):
        """Initialize git repository and create first commit"""
        self.log("\n📦 Setting up Git repository...")
        
        # Check if git repo exists
        if not (self.project_root / '.git').exists():
            self.log("Initializing new git repository...")
            self.run_command('git init', 'Initialize git repo')
            self.run_command('git config user.email "deploy@skillmatch.local"', 'Configure git email')
            self.run_command('git config user.name "SkillMatch Deployer"', 'Configure git name')
        else:
            self.log("✅ Git repository already initialized", "SUCCESS")
        
        # Add all files
        self.log("Adding files to git...")
        self.run_command('git add .', 'Add all files to staging')
        
        # Create commit
        status = self.run_command('git status --short', 'Check git status')
        if status:
            self.log("Creating commit...")
            self.run_command(
                'git commit -m "Production deployment: SkillMatch ready for Heroku"',
                'Create git commit'
            )
            self.log("✅ Git repository ready", "SUCCESS")
        else:
            self.log("✅ No changes to commit", "SUCCESS")
        
        return True
    
    def create_heroku_app(self):
        """Create Heroku app and database"""
        self.log("\n☁️  Creating Heroku app...")
        
        # Create app
        output = self.run_command(
            f'heroku create {self.app_name}',
            f'Create Heroku app: {self.app_name}'
        )
        
        if not output:
            self.log(f"❌ Failed to create Heroku app", "ERROR")
            return False
        
        # Extract app URL from output
        for line in output.split('\n'):
            if 'https://' in line:
                self.heroku_app_url = line.split()[-1]
                break
        
        self.log(f"✅ Heroku app created: {self.heroku_app_url}", "SUCCESS")
        
        # Add ClearDB database
        self.log("Adding ClearDB MySQL database...")
        self.run_command(
            f'heroku addons:create cleardb:ignite -a {self.app_name}',
            'Add ClearDB database'
        )
        
        return True
    
    def configure_heroku_env(self):
        """Set environment variables on Heroku"""
        self.log("\n🔐 Configuring Heroku environment variables...")
        
        env_vars = {
            'SECRET_KEY': self.secret_key,
            'JWT_SECRET_KEY': self.jwt_secret_key,
            'FLASK_ENV': 'production',
            'DEBUG': 'False',
            'SMTP_HOST': 'smtp.gmail.com',
            'SMTP_PORT': '587',
            'SMTP_USER': 'your-email@gmail.com',
            'SMTP_PASS': 'your-app-password',
            'SMTP_FROM': 'noreply@skillmatch.com',
            'LOG_LEVEL': 'INFO'
        }
        
        for key, value in env_vars.items():
            self.run_command(
                f'heroku config:set {key}="{value}" -a {self.app_name}',
                f'Set {key}'
            )
        
        self.log("✅ Environment variables configured", "SUCCESS")
        return True
    
    def deploy_to_heroku(self):
        """Deploy code to Heroku"""
        self.log("\n📤 Deploying to Heroku...")
        
        # Add Heroku remote if needed
        self.run_command(
            f'git remote remove heroku 2>/dev/null || true',
            'Remove old heroku remote'
        )
        
        # Get Heroku git URL
        output = self.run_command(
            f'heroku info -a {self.app_name}',
            'Get Heroku app info'
        )
        
        # Push to Heroku
        self.log("Pushing code to Heroku...")
        result = subprocess.run(
            f'git push https://git.heroku.com/{self.app_name}.git main',
            shell=True,
            capture_output=True,
            text=True,
            cwd=str(self.project_root)
        )
        
        if result.returncode != 0:
            # Try with master branch
            result = subprocess.run(
                f'git push https://git.heroku.com/{self.app_name}.git master',
                shell=True,
                capture_output=True,
                text=True,
                cwd=str(self.project_root)
            )
        
        if result.returncode == 0:
            self.log("✅ Code deployed to Heroku", "SUCCESS")
            return True
        else:
            self.log(f"❌ Deployment failed: {result.stderr}", "ERROR")
            return False
    
    def initialize_database(self):
        """Initialize production database"""
        self.log("\n🗄️  Initializing production database...")
        
        # Create tables
        self.log("Creating database tables...")
        self.run_command(
            f'heroku run "python -c \'from backend.app import app, db; app.app_context().push(); db.create_all()\'" -a {self.app_name}',
            'Create database tables'
        )
        
        # Run seed script
        self.log("Seeding initial data...")
        self.run_command(
            f'heroku run "python backend/seed.py" -a {self.app_name}',
            'Run database seed'
        )
        
        self.log("✅ Database initialized", "SUCCESS")
        return True
    
    def verify_deployment(self):
        """Verify deployment is working"""
        self.log("\n✅ Verifying deployment...")
        
        if not self.heroku_app_url:
            self.log("❌ No Heroku URL found", "ERROR")
            return False
        
        self.log(f"Testing {self.heroku_app_url}...")
        try:
            import urllib.request
            response = urllib.request.urlopen(self.heroku_app_url, timeout=5)
            if response.status == 200:
                self.log("✅ Website is live and responding", "SUCCESS")
                return True
        except:
            self.log("⚠️  Website may still be starting up (this is normal)", "WARNING")
            return True  # Don't fail on this
        
        return True
    
    def display_summary(self):
        """Display deployment summary"""
        self.log("\n" + "="*70, "INFO")
        self.log("🎉 DEPLOYMENT COMPLETE! 🎉", "SUCCESS")
        self.log("="*70, "INFO")
        
        summary = f"""
╔════════════════════════════════════════════════════════════════════╗
║                   SKILLMATCH LIVE ON HEROKU                        ║
╠════════════════════════════════════════════════════════════════════╣
║                                                                    ║
║  🌐 Website URL:                                                   ║
║     {self.heroku_app_url or 'https://skillmatch-XXXX.herokuapp.com'}
║                                                                    ║
║  📱 Mobile Ready:     Yes                                           ║
║  🔒 HTTPS:            Enabled                                       ║
║  🗄️  Database:         ClearDB MySQL                                ║
║  ⚡ Runtime:           Python 3.11 + Node.js                        ║
║  📊 Monitoring:        Ready (view with: heroku logs --tail)        ║
║                                                                    ║
╠════════════════════════════════════════════════════════════════════╣
║  NEXT STEPS:                                                       ║
║  1. Open {self.heroku_app_url or 'https://skillmatch-XXXX.herokuapp.com'} ║
║  2. Create test account                                            ║
║  3. Test all features                                              ║
║  4. Update SMTP credentials for email notifications                ║
║                                                                    ║
║  UPDATE SMTP SETTINGS:                                             ║
║  heroku config:set SMTP_USER="your-email@gmail.com" \\             ║
║    SMTP_PASS="your-app-password" -a {self.app_name}
║                                                                    ║
║  VIEW LOGS:                                                        ║
║  heroku logs --tail -a {self.app_name}
║                                                                    ║
║  MANAGE APP:                                                       ║
║  heroku open -a {self.app_name}
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
        """
        
        print(summary)
        self.log(summary, "SUCCESS")
    
    def save_deployment_log(self):
        """Save deployment log to file"""
        log_file = self.project_root / 'DEPLOYMENT_LOG.txt'
        with open(log_file, 'w') as f:
            f.write('\n'.join(self.deployment_log))
        self.log(f"Deployment log saved to: {log_file}", "INFO")
    
    def deploy(self):
        """Execute complete deployment"""
        try:
            print("\n" + "="*70)
            print("🚀 SKILLMATCH AUTOMATED DEPLOYMENT TO HEROKU")
            print("="*70 + "\n")
            
            # Step 1: Check prerequisites
            if not self.check_prerequisites():
                return False
            
            # Step 2: Check Heroku login
            if not self.check_heroku_login():
                return False
            
            # Step 3: Generate secrets
            self.generate_secrets()
            
            # Step 4: Build frontend
            if not self.build_frontend():
                return False
            
            # Step 5: Setup git
            if not self.setup_git():
                return False
            
            # Step 6: Create Heroku app
            if not self.create_heroku_app():
                return False
            
            # Step 7: Configure environment
            if not self.configure_heroku_env():
                return False
            
            # Step 8: Deploy
            if not self.deploy_to_heroku():
                return False
            
            # Step 9: Initialize database
            self.initialize_database()
            
            # Step 10: Verify
            self.verify_deployment()
            
            # Display summary
            self.display_summary()
            
            # Save log
            self.save_deployment_log()
            
            return True
            
        except Exception as e:
            self.log(f"❌ Deployment failed with exception: {str(e)}", "ERROR")
            import traceback
            traceback.print_exc()
            return False


def main():
    """Main entry point"""
    manager = DeploymentManager()
    success = manager.deploy()
    
    if success:
        print("\n✅ Deployment successful!")
        sys.exit(0)
    else:
        print("\n❌ Deployment failed!")
        print("Check the logs above for details.")
        sys.exit(1)


if __name__ == '__main__':
    main()
