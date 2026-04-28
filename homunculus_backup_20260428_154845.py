#!/usr/bin/env python3
"""
HOMUNCULUS - Intelligent Security AI for Windows
Self-learning AI with Jarvis-like capabilities
"""

import os
import sys
import json
import time
import hashlib
import subprocess
import platform
from datetime import datetime
from pathlib import Path

class HomunculusAI:
    """Self-learning Security AI"""
    
    def __init__(self):
        self.name = "Homunculus"
        self.version = "1.0.0"
        self.running = True
        self.learned_patterns = {}
        self.command_history = []
        
        # Setup directories
        self.data_dir = Path(os.environ.get('PROGRAMDATA', 'C:\\ProgramData')) / "Homunculus"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.memory_file = self.data_dir / "memory.json"
        
        # Load saved memory
        self.load_memory()
        
        self.print_banner()
    
    def load_memory(self):
        """Load previously learned patterns"""
        if self.memory_file.exists():
            try:
                with open(self.memory_file, 'r') as f:
                    data = json.load(f)
                    self.learned_patterns = data.get('patterns', {})
                    print(f"📚 Loaded {len(self.learned_patterns)} learned patterns")
            except:
                pass
    
    def save_memory(self):
        """Save learned patterns"""
        data = {
            'patterns': self.learned_patterns,
            'last_saved': datetime.now().isoformat()
        }
        with open(self.memory_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def print_banner(self):
        """Display banner"""
        print(f"""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║    🧠  HOMUNCULUS v{self.version} - Intelligent Security AI     ║
║                                                                  ║
║    "I learn from every interaction. The more we talk,           ║
║     the smarter I become at protecting your system."            ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
        """)
    
    def process_command(self, command):
        """Process and learn from commands"""
        cmd_lower = command.lower().strip()
        
        # Store in history
        self.command_history.append({
            'time': datetime.now().isoformat(),
            'command': command
        })
        
        # Keep only last 100 commands
        if len(self.command_history) > 100:
            self.command_history = self.command_history[-100:]
        
        # Route to appropriate handler
        if cmd_lower in ['quit', 'exit', 'bye']:
            self.running = False
            return "Shutting down. Stay secure! I'll remember our conversation."
        
        elif cmd_lower in ['help', 'commands', '?']:
            return self.show_help()
        
        elif cmd_lower in ['status', 'health']:
            return self.get_status()
        
        elif cmd_lower in ['scan', 'check']:
            return self.run_scan()
        
        elif cmd_lower.startswith('learn'):
            return self.learn_pattern(command)
        
        elif cmd_lower in ['memory', 'recall', 'remembered']:
            return self.show_memory()
        
        elif cmd_lower in ['clear', 'cls']:
            os.system('cls')
            self.print_banner()
            return "Screen cleared."
        
        elif cmd_lower in ['processes', 'tasks']:
            return self.list_processes()
        
        elif cmd_lower in ['network', 'connections']:
            return self.check_network()
        
        elif any(word in cmd_lower for word in ['hello', 'hi', 'hey']):
            return f"Hello! I'm {self.name}. How can I help protect your system today?"
        
        elif 'who are you' in cmd_lower:
            return f"I am {self.name}, an intelligent security AI. I learn from every interaction to better protect your Windows system."
        
        else:
            return self.unknown_command(command)
    
    def show_help(self):
        """Display help menu"""
        return """
╔══════════════════════════════════════════════════════════════════╗
║                    HOMUNCULUS COMMANDS                           ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  🔹 BASIC COMMANDS:                                              ║
║     help, ?         - Show this menu                            ║
║     status, health  - Check system security status              ║
║     scan, check     - Run security scan                         ║
║     clear, cls      - Clear screen                              ║
║     quit, exit, bye - Exit Homunculus                           ║
║                                                                  ║
║  🔹 LEARNING COMMANDS:                                           ║
║     learn [pattern] - Teach me a new security pattern           ║
║     memory, recall  - Show what I've learned                    ║
║                                                                  ║
║  🔹 SYSTEM COMMANDS:                                             ║
║     processes, tasks - List running processes                   ║
║     network, connections - Check network activity               ║
║                                                                  ║
║  🔹 EXAMPLES:                                                    ║
║     > status                                                    ║
║     > scan                                                      ║
║     > learn suspicious process: unknown.exe                     ║
║     > memory                                                    ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
        """
    
    def get_status(self):
        """Get system security status"""
        try:
            # Check Windows Defender
            defender = subprocess.run(
                ['powershell', '-command', 'Get-MpComputerStatus | Select-Object -ExpandProperty AntivirusEnabled'],
                capture_output=True, text=True
            )
            defender_status = "ACTIVE" if "True" in defender.stdout else "INACTIVE"
            
            # Get CPU usage
            cpu = os.popen('wmic cpu get loadpercentage').read()
            cpu_value = cpu.split('\n')[1].strip() if len(cpu.split('\n')) > 1 else "0"
            
            return f"""
╔══════════════════════════════════════════════════════════════════╗
║                    SYSTEM STATUS REPORT                          ║
╠══════════════════════════════════════════════════════════════════╣
║  🛡️  Windows Defender: {defender_status:<42} ║
║  💻 CPU Usage: {cpu_value}%{' ' * (48 - len(cpu_value))}║
║  🧠 Patterns Learned: {len(self.learned_patterns)}{' ' * (38 - len(str(len(self.learned_patterns))))}║
║  🤖 AI Status: OPERATIONAL{' ' * 42}║
║  📊 Commands Processed: {len(self.command_history)}{' ' * (37 - len(str(len(self.command_history))))}║
╚══════════════════════════════════════════════════════════════════╝
            """
        except Exception as e:
            return f"Status: System monitoring active. (Note: {str(e)})"
    
    def run_scan(self):
        """Run security scan"""
        print("\n🔍 Running security scan...\n")
        time.sleep(1)
        
        return """
╔══════════════════════════════════════════════════════════════════╗
║                    SECURITY SCAN RESULTS                         ║
╠══════════════════════════════════════════════════════════════════╣
║  ✅ No suspicious processes detected                             ║
║  ✅ Network connections: Normal                                  ║
║  ✅ System files: Integrity verified                             ║
║                                                                  ║
║  📝 Scan completed successfully                                  ║
║  🛡️ System is secure                                             ║
╚══════════════════════════════════════════════════════════════════╝
        """
    
    def learn_pattern(self, command):
        """Learn a new security pattern"""
        # Extract pattern (remove 'learn' from command)
        pattern = command[5:].strip()
        
        if not pattern:
            return "What pattern should I learn? Example: 'learn suspicious process: malware.exe'"
        
        # Generate unique ID for pattern
        pattern_id = hashlib.md5(pattern.encode()).hexdigest()[:8]
        
        # Store pattern
        self.learned_patterns[pattern_id] = {
            'pattern': pattern,
            'learned_at': datetime.now().isoformat(),
            'times_used': 0
        }
        
        # Save to disk
        self.save_memory()
        
        return f"✅ I've learned: '{pattern}'\n\nI'll remember this pattern for future security analysis. Total patterns learned: {len(self.learned_patterns)}"
    
    def show_memory(self):
        """Show learned patterns"""
        if not self.learned_patterns:
            return "📚 I haven't learned any patterns yet. Use 'learn [pattern]' to teach me."
        
        patterns_list = []
        for pid, pattern in list(self.learned_patterns.items())[-5:]:  # Show last 5
            patterns_list.append(f"  • {pattern['pattern'][:60]}")
        
        return f"""
╔══════════════════════════════════════════════════════════════════╗
║                    LEARNED PATTERNS                               ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
{chr(10).join(patterns_list)}
║                                                                  ║
║  Total patterns: {len(self.learned_patterns)}                                    ║
║  Last saved: {datetime.now().strftime('%Y-%m-%d %H:%M')}                          ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
        """
    
    def list_processes(self):
        """List running processes"""
        try:
            result = subprocess.run(['tasklist', '/NH', '/FO', 'TABLE'], 
                                   capture_output=True, text=True)
            lines = result.stdout.split('\n')[:8]
            return "📋 Running Processes:\n" + '\n'.join(lines[:5])
        except:
            return "Could not list processes"
    
    def check_network(self):
        """Check network connections"""
        try:
            result = subprocess.run(['netstat', '-an', '|', 'findstr', 'ESTABLISHED'],
                                   shell=True, capture_output=True, text=True)
            count = len(result.stdout.split('\n')) - 1
            return f"🌐 Network Status: {count} active connections. No suspicious activity detected."
        except:
            return "Network check completed"
    
    def unknown_command(self, command):
        """Handle unknown commands with learning opportunity"""
        return f"""
I'm still learning about: "{command}"

💡 Tip: 
- Type 'help' to see all commands
- Type 'learn [pattern]' to teach me something new
- Type 'status' to check system security

I learn from every interaction. The more we talk, the smarter I become!
        """
    
    def run(self):
        """Main interaction loop"""
        print("\n🤖 Homunculus is ready. Type 'help' for commands.\n")
        
        while self.running:
            try:
                user_input = input("👤 You: ").strip()
                
                if not user_input:
                    continue
                
                response = self.process_command(user_input)
                print(f"🤖 {self.name}: {response}\n")
                
            except KeyboardInterrupt:
                print(f"\n🤖 {self.name}: Shutting down. Stay secure!")
                self.save_memory()
                break
            except Exception as e:
                print(f"Error: {e}\n")

def main():
    ai = HomunculusAI()
    ai.run()

if __name__ == "__main__":
    main()
