import sys
import time
import subprocess
import os 
import socket 
import hashlib 
import random 
import platform 
from concurrent.futures import ThreadPoolExecutor

try:
    # المكتبات الأساسية
    import requests
    from colorama import Fore, Style, init
    import whois 
    import psutil # للميزة 33 (Device Info)
    
    init(autoreset=True) 

except ImportError:
    # رسالة الخطأ
    print("\n" + Fore.RED + "=============================================")
    print(Fore.RED + Style.BRIGHT + "[!] خطأ: المكتبات الأساسية غير مثبتة!")
    print(Fore.YELLOW + "[!] يرجى تنفيذ الأمر التالي ثم إعادة تشغيل الأداة:")
    print(Fore.CYAN + "=============================================")
    print(Fore.WHITE + "    pip install requests colorama python-whois psutil") 
    print(Fore.CYAN + "=============================================")
    sys.exit(1)

# تصميم الشعار الجديد: ZERO
def print_logo():
    print(Fore.RED + Style.BRIGHT + "=======================================================")
    print(Fore.YELLOW + Style.BRIGHT + "   ______  ______ ______ ______ ")
    print(Fore.RED + Style.BRIGHT + "  / ____/ / ____// __ \ / ____/")
    print(Fore.CYAN + Style.BRIGHT + " / / __  / / __ / / / / / __  ")
    print(Fore.YELLOW + Style.BRIGHT + "/ // / / // // // / // /  ")
    print(Fore.RED + Style.BRIGHT + "// \/ \/ \_/   ")
    print(Fore.RED + Style.BRIGHT + "=======================================================")
    print(Fore.YELLOW + Style.BRIGHT + "            [ أداة الحماية و الإختراق ]")
    print(Fore.RED + Style.BRIGHT + "=======================================================")

def print_menu():
    print_logo()
    print(Fore.CYAN + "[ اختر أداة للتشغيل !!]")
    
    # الأدوات الأساسية (1-16)
    print(Fore.GREEN + "[1] Web Login Tester")
    print(Fore.GREEN + "[2] Spam Report Simulator (وهمي)")
    print(Fore.MAGENTA + "[3] Wi-Fi Monitor (وهمي)")
    print(Fore.BLUE + Style.BRIGHT + "[4] Privacy Mode (تشغيل/إيقاف Tor)")
    print(Fore.CYAN + "[5] File Cleanup (تنظيف مؤقت)")
    print(Fore.CYAN + "[6] Public IP Info (معلومات IP العام)")
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.YELLOW + "[7] Port Scanner")
    print(Fore.YELLOW + "[8] Web Header Analyzer")
    print(Fore.YELLOW + "[9] Local IP Finder")
    print(Fore.YELLOW + "[10] Banner Grabbing")
    print(Fore.YELLOW + "[11] Subdomain Scanner")
    print(Fore.YELLOW + "[12] Basic Hash Cracker (MD5)")
    print(Fore.YELLOW + "[13] Robots.txt Analyzer")
    print(Fore.YELLOW + "[14] OSINT Investigator (المحقق)")
    print(Fore.YELLOW + "[15] Whois Lookup")
    print(Fore.YELLOW + "[16] Traceroute (تتبع المسار)")
    print(Fore.RED + "-------------------------------------------------------")
    
    # أدوات التتبع (أكثر من طريقة)
    print(Fore.BLUE + Style.BRIGHT + "[17] IP Geolocation (تتبع الموقع - الطريقة الأولى)") 
    print(Fore.BLUE + Style.BRIGHT + "[18] Reverse DNS Lookup")
    print(Fore.BLUE + Style.BRIGHT + "[19] Ping Host")
    print(Fore.BLUE + Style.BRIGHT + "[34] Advanced Geo-IP (تتبع متقدم + ISP - الطريقة الثانية)") # <--- الأداة الجديدة 
    print(Fore.RED + "-------------------------------------------------------")
    
    # أدوات أخرى (20-32)
    print(Fore.MAGENTA + "[20] Shodan Search (يتطلب API)")
    print(Fore.MAGENTA + "[21] DNS Records Enumerator")
    print(Fore.MAGENTA + "[22] Directory Fuzzer")
    print(Fore.MAGENTA + "[23] HTTP Method Tester")
    print(Fore.MAGENTA + "[24] MAC Address Vendor Lookup")
    print(Fore.MAGENTA + "[25] Password Strength Checker (وهمي)")
    print(Fore.MAGENTA + "[26] Nmap Script Runner (محاكاة)")
    print(Fore.MAGENTA + "[27] Proxy/VPN Detector (محاكاة)")
    print(Fore.MAGENTA + "[28] Fake Email Generator")
    print(Fore.MAGENTA + "[29] File Metadata Extractor (محاكاة)")
    print(Fore.MAGENTA + "[30] Reverse IP Domain Check (محاكاة)")
    print(Fore.MAGENTA + "[31] URL Shortener Detector")
    print(Fore.MAGENTA + "[32] Full System Info")
    print(Fore.RED + "-------------------------------------------------------")
    
    # ميزة معلومات الجهاز الجديدة
    print(Fore.YELLOW + Style.BRIGHT + "[33] Device Info Collector (معلومات الجهاز الأخلاقية)") 
    
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.RED + "[35] خروج") # تم تغيير رقم الخروج
    try:
        choice = input(Fore.YELLOW + ">>> إدخال الخيار: ")
        return choice
    except:
        return '35'


# --- الدوال الأساسية (تم حذفها للاختصار، يجب أن تبقى في ملفك) ---

# دالة Geo-IP (الطريقة الأولى) - الخيار 17
def ip_geolocation():
    print(Fore.BLUE + Style.BRIGHT + "\n--- [ 17 ] IP Geolocation (تتبع الموقع - الطريقة الأولى) ---")
    target_ip = input(Fore.YELLOW + "أدخل عنوان IP المستهدف: " + Style.RESET_ALL)
    try:
        geo_response = requests.get(f'http://ip-api.com/json/{target_ip}', timeout=10)
        geo_data
