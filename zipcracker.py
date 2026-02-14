#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZIP Password Cracker - Team Cyber 101 BD
Termux Optimized Version v3.0
"""

import zipfile
import itertools
import string
import time
import sys
import os
import argparse
import signal
from threading import Thread
from datetime import datetime
from tqdm import tqdm
import colorama
from colorama import Fore, Back, Style

# Initialize colorama
colorama.init(autoreset=True)

class ZipCracker:
    def __init__(self):
        self.found = False
        self.password = None
        self.attempts = 0
        self.start_time = None
        self.total_attempts = 0
        self.lock = False
        self.colors = {
            'header': Fore.CYAN + Style.BRIGHT,
            'success': Fore.GREEN + Style.BRIGHT,
            'error': Fore.RED + Style.BRIGHT,
            'warning': Fore.YELLOW + Style.BRIGHT,
            'info': Fore.BLUE + Style.BRIGHT,
            'reset': Style.RESET_ALL
        }
        
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
        
    def print_banner(self):
        """Display stylish banner"""
        banner = f"""
{self.colors['header']}
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║     ███████╗██╗██████╗      ██████╗██████╗  █████╗  ██████╗██╗  ██╗███████╗██████╗ 
║     ╚══███╔╝██║██╔══██╗    ██╔════╝██╔══██╗██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
║       ███╔╝ ██║██████╔╝    ██║     ██████╔╝███████║██║     █████╔╝ █████╗  ██████╔╝
║      ███╔╝  ██║██╔═══╝     ██║     ██╔══██╗██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗
║     ███████╗██║██║         ╚██████╗██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║
║     ╚══════╝╚═╝╚═╝          ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
║                                                                  ║
║                    🔐 ZIP CRACKER TOOL v3.0 🔐                  ║
║                    📱 Termux Optimized Version                  ║
║                    👥 Team Cyber 101 BD                         ║
╚══════════════════════════════════════════════════════════════════╝
{self.colors['reset']}
        """
        print(banner)
        
    def print_menu(self):
        """Display main menu"""
        menu = f"""
{self.colors['header']}╔════════════════════════════════════════════════════════════╗
║                     ATTACK METHODS                          ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  {self.colors['info']}[1]{self.colors['reset']} 📚 Dictionary Attack                            {self.colors['header']}║
║  {self.colors['info']}[2]{self.colors['reset']} 🔢 Brute Force Attack (Basic)                    {self.colors['header']}║
║  {self.colors['info']}[3]{self.colors['reset']} ⚙️  Custom Brute Force                          {self.colors['header']}║
║  {self.colors['info']}[4]{self.colors['reset']} 🚀 Multi-Threaded Attack                        {self.colors['header']}║
║  {self.colors['info']}[5]{self.colors['reset']} 📊 View Statistics                              {self.colors['header']}║
║  {self.colors['info']}[6]{self.colors['reset']} ℹ️  Help & Info                                 {self.colors['header']}║
║  {self.colors['info']}[0]{self.colors['reset']} 🚪 Exit                                         {self.colors['header']}║
║                                                            ║
╚════════════════════════════════════════════════════════════╝{self.colors['reset']}
        """
        print(menu)
        
    def print_progress_box(self, current, total, status="Running"):
        """Display progress in a box"""
        percent = (current / total) * 100 if total > 0 else 0
        bar_length = 40
        filled = int(bar_length * current // total) if total > 0 else 0
        bar = '█' * filled + '░' * (bar_length - filled)
        
        elapsed = time.time() - self.start_time if self.start_time else 0
        speed = current / elapsed if elapsed > 0 else 0
        
        box = f"""
{self.colors['header']}┌─────────────────────────────────────────────────────────┐
│                     PROGRESS STATUS                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  {self.colors['info']}Status:{self.colors['reset']} {status:<20} {self.colors['info']}Time:{self.colors['reset']} {elapsed:.1f}s      │
│                                                         │
│  {bar}  │
│  {self.colors['info']}Progress:{self.colors['reset']} {current:>8,}/{total:<8,} ({percent:.1f}%)        │
│  {self.colors['info']}Speed:{self.colors['reset']} {speed:>8,.1f} tries/sec                   │
│  {self.colors['info']}Attempts:{self.colors['reset']} {self.attempts:>10,}                      │
│                                                         │
└─────────────────────────────────────────────────────────┘{self.colors['reset']}
        """
        sys.stdout.write('\r' + box)
        sys.stdout.flush()
        
    def print_success_box(self, password):
        """Display success message in a box"""
        box = f"""
{self.colors['success']}╔════════════════════════════════════════════════════════════╗
║                     🎉 SUCCESS! 🎉                         ║
╠════════════════════════════════════════════════════════════╣
║                                                           ║
║  {self.colors['warning']}🔓 PASSWORD FOUND:{self.colors['reset']}                                     ║
║  {self.colors['header']}┌─────────────────────────────────────────────────┐{self.colors['reset']}     ║
║  {self.colors['header']}│{self.colors['success']}  {password:<47}{self.colors['header']} │{self.colors['reset']}     ║
║  {self.colors['header']}└─────────────────────────────────────────────────┘{self.colors['reset']}     ║
║                                                           ║
║  {self.colors['info']}⏱️  Time Elapsed:{self.colors['reset']} {time.time()-self.start_time:.1f}s                    ║
║  {self.colors['info']}🔄 Total Attempts:{self.colors['reset']} {self.attempts:,}                          ║
║  {self.colors['info']}⚡ Average Speed:{self.colors['reset']} {self.attempts/(time.time()-self.start_time):.1f}/s           ║
║                                                           ║
╚════════════════════════════════════════════════════════════╝{self.colors['reset']}
        """
        print(box)
        
    def print_error_box(self, message):
        """Display error message in a box"""
        box = f"""
{self.colors['error']}╔════════════════════════════════════════════════════════════╗
║                        ❌ ERROR ❌                         ║
╠════════════════════════════════════════════════════════════╣
║                                                           ║
║  {self.colors['warning']}{message:<53}{self.colors['reset']}{self.colors['error']}  ║
║                                                           ║
╚════════════════════════════════════════════════════════════╝{self.colors['reset']}
        """
        print(box)
        
    def check_zip(self, zip_path):
        """Validate ZIP file"""
        if not os.path.exists(zip_path):
            self.print_error_box(f"File not found: {zip_path}")
            return False
        try:
            with zipfile.ZipFile(zip_path, 'r') as zf:
                if zf.testzip():
                    self.print_error_box("ZIP file is corrupted!")
                    return False
                return True
        except zipfile.BadZipFile:
            self.print_error_box("Invalid ZIP file!")
            return False
        except Exception as e:
            self.print_error_box(f"Error: {str(e)}")
            return False
            
    def try_password(self, zip_path, password):
        """Try a single password"""
        try:
            with zipfile.ZipFile(zip_path, 'r') as zf:
                zf.extractall(pwd=password.encode('utf-8', errors='ignore'))
                return True
        except:
            return False
            
    def dictionary_attack(self, zip_path, wordlist_path, threads=1):
        """Perform dictionary attack"""
        if not os.path.exists(wordlist_path):
            self.print_error_box(f"Wordlist not found: {wordlist_path}")
            return None
            
        print(f"{self.colors['info']}[+] Loading wordlist...{self.colors['reset']}")
        
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            passwords = [line.strip() for line in f]
            
        total = len(passwords)
        print(f"{self.colors['info']}[+] Loaded {total:,} passwords{self.colors['reset']}\n")
        
        self.start_time = time.time()
        
        for i, pwd in enumerate(tqdm(passwords, desc="Cracking", unit="pwd", 
                                    bar_format="{l_bar}%s{bar}%s{r_bar}" % 
                                    (Fore.BLUE, Fore.RESET))):
            if self.found:
                break
                
            if self.try_password(zip_path, pwd):
                self.found = True
                self.password = pwd
                self.attempts = i + 1
                self.print_success_box(pwd)
                return pwd
                
        if not self.found:
            self.print_error_box("Password not found in wordlist!")
            
        return None
        
    def brute_force_basic(self, zip_path, max_length=4, charset=None):
        """Perform basic brute force attack"""
        if charset is None:
            charset = string.ascii_lowercase + string.digits
            
        total_combinations = sum(len(charset) ** i for i in range(1, max_length + 1))
        
        print(f"{self.colors['info']}[+] Character set: {charset}{self.colors['reset']}")
        print(f"{self.colors['info']}[+] Max length: {max_length}{self.colors['reset']}")
        print(f"{self.colors['info']}[+] Total combinations: {total_combinations:,}{self.colors['reset']}\n")
        
        self.start_time = time.time()
        
        for length in range(1, max_length + 1):
            if self.found:
                break
                
            for combo in itertools.product(charset, repeat=length):
                if self.found:
                    break
                    
                password = ''.join(combo)
                self.attempts += 1
                
                if self.try_password(zip_path, password):
                    self.found = True
                    self.password = password
                    self.print_success_box(password)
                    return password
                    
                if self.attempts % 1000 == 0:
                    self.print_progress_box(self.attempts, total_combinations)
                    
        if not self.found:
            self.print_error_box("Password not found!")
            
        return None
        
    def multi_threaded_attack(self, zip_path, wordlist_path, num_threads=4):
        """Multi-threaded dictionary attack"""
        if not os.path.exists(wordlist_path):
            self.print_error_box(f"Wordlist not found: {wordlist_path}")
            return None
            
        print(f"{self.colors['info']}[+] Loading wordlist...{self.colors['reset']}")
        
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            passwords = [line.strip() for line in f]
            
        total = len(passwords)
        chunk_size = total // num_threads
        
        print(f"{self.colors['info']}[+] Using {num_threads} threads{self.colors['reset']}")
        print(f"{self.colors['info']}[+] Total passwords: {total:,}{self.colors['reset']}\n")
        
        self.start_time = time.time()
        threads = []
        
        for i in range(num_threads):
            start = i * chunk_size
            end = start + chunk_size if i < num_threads - 1 else total
            chunk = passwords[start:end]
            
            thread = Thread(target=self._thread_worker, args=(zip_path, chunk))
            thread.start()
            threads.append(thread)
            
        for thread in threads:
            thread.join()
            
        if not self.found:
            self.print_error_box("Password not found!")
            
        return self.password
        
    def _thread_worker(self, zip_path, password_chunk):
        """Worker thread for multi-threaded attack"""
        for pwd in password_chunk:
            if self.found:
                break
                
            if self.try_password(zip_path, pwd):
                self.found = True
                self.password = pwd
                self.print_success_box(pwd)
                break
                
    def save_result(self, zip_path, password):
        """Save cracked password to file"""
        try:
            os.makedirs('results', exist_ok=True)
            with open("results/cracked.log", "a") as f:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] {zip_path} -> {password}\n")
            print(f"{self.colors['success']}[+] Result saved to results/cracked.log{self.colors['reset']}")
        except Exception as e:
            print(f"{self.colors['error']}[-] Failed to save result: {e}{self.colors['reset']}")
            
    def show_help(self):
        """Display help information"""
        help_text = f"""
{self.colors['header']}╔════════════════════════════════════════════════════════════╗
║                     HELP & INFORMATION                     ║
╠════════════════════════════════════════════════════════════╣
║                                                           ║
║  {self.colors['info']}COMMAND LINE USAGE:{self.colors['reset']}                                      ║
║                                                           ║
║  python zipcracker.py -f <zipfile> -w <wordlist>         ║
║  python zipcracker.py -f <zipfile> -b -l 4               ║
║  python zipcracker.py -f <zipfile> -c "abc123" -max 3    ║
║                                                           ║
║  {self.colors['info']}ARGUMENTS:{self.colors['reset']}                                            ║
║  -f, --file       ZIP file path                           ║
║  -w, --wordlist   Wordlist file path                      ║
║  -b, --bruteforce Enable brute force mode                 ║
║  -c, --charset    Custom character set                    ║
║  -l, --max-length Maximum password length                 ║
║  -t, --threads    Number of threads                       ║
║                                                           ║
║  {self.colors['info']}EXAMPLES:{self.colors['reset']}                                             ║
║  Dictionary: python zipcracker.py -f secret.zip -w common.txt║
║  Brute: python zipcracker.py -f secret.zip -b -l 4       ║
║  Custom: python zipcracker.py -f secret.zip -c "123" -max 3║
║                                                           ║
╚════════════════════════════════════════════════════════════╝{self.colors['reset']}
        """
        print(help_text)
        
    def show_stats(self):
        """Display statistics"""
        stats_text = f"""
{self.colors['header']}╔════════════════════════════════════════════════════════════╗
║                     TOOL STATISTICS                        ║
╠════════════════════════════════════════════════════════════╣
║                                                           ║
║  {self.colors['info']}Version:{self.colors['reset']} 3.0                                           ║
║  {self.colors['info']}Author:{self.colors['reset']} Team Cyber 101 BD                              ║
║  {self.colors['info']}Platform:{self.colors['reset']} Termux                                        ║
║  {self.colors['info']}Python:{self.colors['reset']} 3.8+                                           ║
║                                                           ║
║  {self.colors['info']}Total Cracking Sessions:{self.colors['reset']} -                             ║
║  {self.colors['info']}Passwords Found:{self.colors['reset']} -                                     ║
║  {self.colors['info']}Success Rate:{self.colors['reset']} -                                         ║
║                                                           ║
╚════════════════════════════════════════════════════════════╝{self.colors['reset']}
        """
        print(stats_text)
        
    def main(self):
        """Main function"""
        parser = argparse.ArgumentParser(description='ZIP Password Cracker')
        parser.add_argument('-f', '--file', help='ZIP file path')
        parser.add_argument('-w', '--wordlist', help='Wordlist file path')
        parser.add_argument('-b', '--bruteforce', action='store_true', help='Brute force mode')
        parser.add_argument('-c', '--charset', help='Custom character set')
        parser.add_argument('-l', '--max-length', type=int, default=4, help='Max password length')
        parser.add_argument('-t', '--threads', type=int, default=1, help='Number of threads')
        
        args = parser.parse_args()
        
        if len(sys.argv) > 1:
            # Command line mode
            if args.file:
                if not self.check_zip(args.file):
                    return
                    
                if args.bruteforce:
                    self.brute_force_basic(args.file, args.max_length, args.charset)
                elif args.wordlist:
                    if args.threads > 1:
                        self.multi_threaded_attack(args.file, args.wordlist, args.threads)
                    else:
                        self.dictionary_attack(args.file, args.wordlist)
            return
            
        # Interactive mode
        while True:
            self.clear_screen()
            self.print_banner()
            self.print_menu()
            
            try:
                choice = input(f"\n{self.colors['info']}[?]{self.colors['reset']} Select option (0-6): ").strip()
                
                if choice == '0':
                    print(f"\n{self.colors['success']}[+] Thank you for using Team Cyber 101 BD Tools!{self.colors['reset']}")
                    break
                    
                elif choice == '6':
                    self.show_help()
                    input(f"\n{self.colors['info']}[+] Press Enter to continue...{self.colors['reset']}")
                    continue
                    
                elif choice == '5':
                    self.show_stats()
                    input(f"\n{self.colors['info']}[+] Press Enter to continue...{self.colors['reset']}")
                    continue
                    
                zip_path = input(f"\n{self.colors['info']}[?]{self.colors['reset']} Enter ZIP file path: ").strip()
                
                if not self.check_zip(zip_path):
                    input(f"\n{self.colors['info']}[+] Press Enter to continue...{self.colors['reset']}")
                    continue
                    
                if choice == '1':
                    wordlist = input(f"{self.colors['info']}[?]{self.colors['reset']} Enter wordlist path: ").strip()
                    self.dictionary_attack(zip_path, wordlist)
                    
                elif choice == '2':
                    try:
                        max_len = int(input(f"{self.colors['info']}[?]{self.colors['reset']} Enter max length (default 4): ") or "4")
                        self.brute_force_basic(zip_path, max_len)
                    except ValueError:
                        self.print_error_box("Invalid input!")
                        
                elif choice == '3':
                    try:
                        charset = input(f"{self.colors['info']}[?]{self.colors['reset']} Enter character set: ").strip()
                        if not charset:
                            charset = string.ascii_lowercase + string.digits
                        min_len = int(input(f"{self.colors['info']}[?]{self.colors['reset']} Enter min length (default 1): ") or "1")
                        max_len = int(input(f"{self.colors['info']}[?]{self.colors['reset']} Enter max length (default 4): ") or "4")
                        self.brute_force_basic(zip_path, max_len, charset)
                    except ValueError:
                        self.print_error_box("Invalid input!")
                        
                elif choice == '4':
                    wordlist = input(f"{self.colors['info']}[?]{self.colors['reset']} Enter wordlist path: ").strip()
                    try:
                        threads = int(input(f"{self.colors['info']}[?]{self.colors['reset']} Enter number of threads (default 4): ") or "4")
                        self.multi_threaded_attack(zip_path, wordlist, threads)
                    except ValueError:
                        self.print_error_box("Invalid input!")
                        
                else:
                    self.print_error_box("Invalid option!")
                    
                if self.found and self.password:
                    save = input(f"\n{self.colors['info']}[?]{self.colors['reset']} Save result? (y/n): ").strip().lower()
                    if save == 'y':
                        self.save_result(zip_path, self.password)
                        
                input(f"\n{self.colors['info']}[+] Press Enter to continue...{self.colors['reset']}")
                
            except KeyboardInterrupt:
                print(f"\n\n{self.colors['warning']}[!] Interrupted by user{self.colors['reset']}")
                break
            except Exception as e:
                self.print_error_box(f"Unexpected error: {str(e)}")
                input(f"\n{self.colors['info']}[+] Press Enter to continue...{self.colors['reset']}")

def signal_handler(sig, frame):
    """Handle Ctrl+C"""
    print(f"\n\n{Fore.YELLOW}[!] Exiting...{Style.RESET_ALL}")
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal_handler)
    cracker = ZipCracker()
    cracker.main()