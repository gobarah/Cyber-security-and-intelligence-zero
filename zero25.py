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
    print(Fore.WHITE + "    pip install requests colorama python-whois psutil --break-system-packages") 
    print(Fore.CYAN + "=============================================")
    sys.exit(1)

# تصميم الشعار (تم إصلاح خطأ 'invalid escape sequence' باستخدام raw strings)
def print_logo():
    print(Fore.RED + Style.BRIGHT + "=======================================================")
    print(Fore.YELLOW + Style.BRIGHT + "   ______  ______ ______ ______ ")
    print(Fore.RED + Style.BRIGHT + r"  / ____/ / ____// __ \ / ____/")
    print(Fore.CYAN + Style.BRIGHT + r" / / __  / / __ / / / / / __  ")
    print(Fore.YELLOW + Style.BRIGHT + r"/ // / / // // // / // /  ")
    print(Fore.RED + Style.BRIGHT + r"// \/ \/ \_/   ")
    print(Fore.RED + Style.BRIGHT + "=======================================================")
    print(Fore.YELLOW + Style.BRIGHT + "            [ أداة الحماية و الإختراق ]")
    print(Fore.RED + Style.BRIGHT + "=======================================================")

# --- دوال الأدوات (Functions) ---

# دالة وهمية للوظائف غير المكتوبة بعد
def placeholder_function(tool_name):
    print(Fore.RED + Style.BRIGHT + f"\n[!] الأداة {tool_name} قيد التطوير أو محاكاة فقط.")
    print(Fore.YELLOW + "[*] ستعود للقائمة الرئيسية خلال 3 ثوان...")
    time.sleep(3)

# 1. Web Login Tester (وهمي)
def web_login_tester():
    placeholder_function("Web Login Tester")

# 4. Privacy Mode (وهمي)
def privacy_mode():
    placeholder_function("Privacy Mode")

# 5. File Cleanup (وهمي)
def file_cleanup():
    placeholder_function("File Cleanup")

# 6. Public IP Info
def public_ip_info():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 6 ] Public IP Info ---")
    try:
        response = requests.get('https://api64.ipify.org?format=json', timeout=5)
        ip = response.json().get('ip')
        print(Fore.GREEN + f"[+] عنوان IP العام: {ip}")
    except requests.exceptions.RequestException:
        print(Fore.RED + "[!] فشل الاتصال للحصول على IP العام.")
    time.sleep(2)

# 7. Port Scanner (وهمي)
def port_scanner():
    placeholder_function("Port Scanner")

# 15. Whois Lookup
def whois_lookup():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 15 ] Whois Lookup ---")
    domain = input(Fore.CYAN + "أدخل النطاق (مثال: google.com): " + Style.RESET_ALL)
    try:
        w = whois.whois(domain)
        print(Fore.GREEN + "[+] تفاصيل WHOIS:")
        print(Fore.WHITE + str(w))
    except Exception as e:
        print(Fore.RED + f"[!] خطأ أثناء الاستعلام: {e}")
    time.sleep(2)

# 17. IP Geolocation (الطريقة الأولى)
def ip_geolocation():
    print(Fore.BLUE + Style.BRIGHT + "\n--- [ 17 ] IP Geolocation (تتبع الموقع - الطريقة الأولى) ---")
    target_ip = input(Fore.YELLOW + "أدخل عنوان IP المستهدف: " + Style.RESET_ALL)
    try:
        geo_response = requests.get(f'http://ip-api.com/json/{target_ip}', timeout=10)
        geo_data = geo_response.json()
        # *تم إصلاح خطأ SyntaxError هنا*
        if geo_data.get('status') == 'success':
            print(Fore.GREEN + "\n[+] تم العثور على التفاصيل:")
            print(Fore.CYAN + "---------------------------------------------")
            print(Fore.WHITE + f"  الدولة: {geo_data.get('country')}")
            print(Fore.WHITE + f"  المدينة: {geo_data.get('city')}")
            print(Fore.CYAN + "---------------------------------------------")
        else:
            print(Fore.RED + f"[!] تعذر جلب الموقع الجغرافي لـ {target_ip}.")
    except requests.exceptions.RequestException:
        print(Fore.RED + "[!] خطأ في الاتصال بخدمة الموقع الجغرافي.")
    print(Fore.BLUE + "--- نهاية التتبع ---")
    time.sleep(2)

# 33. Device Info Collector (معلومات الجهاز)
def device_info_collector():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 33 ] Device Info Collector (معلومات الجهاز الأخلاقية) ---")
    info = {}
    info['Hostname'] = socket.gethostname()
    info['OS_Release'] = platform.system() + " " + platform.release()
    try: # IP المحلي
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80)) 
        info['Local_IP'] = s.getsockname()[0]
        s.close()
    except:
        info['Local_IP'] = "N/A"
    try: # IP العام
        response = requests.get('https://api64.ipify.org?format=json', timeout=5)
        info['Public_IP'] = response.json().get('ip', 'N/A')
    except:
        info['Public_IP'] = "N/A (فشل الاتصال)"
    try: # البطارية
        battery = psutil.sensors_battery()
        info['Battery_Percent'] = f"{battery.percent}%" if battery else "N/A"
    except:
        info['Battery_Percent'] = "N/A"
    try: # مساحة القرص
        disk_usage = psutil.disk_usage('/')
        info['Free_Disk'] = f"{disk_usage.free / (1024**3):.2f} GB"
    except:
        info['Free_Disk'] = "N/A"
        
    info['Simple_Message_1'] = "تم تجميع معلومات الجهاز بنجاح."
    info['Simple_Message_2'] = f"النظام قيد التشغيل: {info['OS_Release']}"

    print(Fore.GREEN + "\n[+] تم تجميع المعلومات الأساسية للجهاز:")
    print(Fore.CYAN + "-------------------------------------------------------")
    for key, value in info.items():
        print(Fore.WHITE + f"  {key.replace('_', ' ').title()}: {value}")
    print(Fore.CYAN + "-------------------------------------------------------")
    print(Fore.YELLOW + "--- نهاية Device Info Collector ---")
    time.sleep(2)

# 34. Advanced Geo-IP (الطريقة الثانية)
def advanced_geo_ip():
    print(Fore.BLUE + Style.BRIGHT + "\n--- [ 34 ] Advanced Geo-IP (تتبع متقدم + ISP - الطريقة الثانية) ---")
    target_ip = input(Fore.YELLOW + "أدخل عنوان IP المستهدف: " + Style.RESET_ALL)
    print(Fore.CYAN + f"[*] جلب المعلومات الجغرافية باستخدام خدمة IP-API.com لـ {target_ip}...")
    try:
        api_url = f"http://ip-api.com/json/{target_ip}?fields=status,country,city,regionName,isp,org,mobile,proxy,query"
        geo_response = requests.get(api_url, timeout=10)
        geo_data = geo_response.json()
        if geo_data.get('status') == 'success':
            print(Fore.GREEN + "\n[+] تفاصيل التتبع المتقدم:")
            print(Fore.CYAN + "---------------------------------------------")
            print(Fore.WHITE + f"  الدولة: {geo_data.get('country')}")
            print(Fore.WHITE + f"  مزود الخدمة (ISP): {geo_data.get('isp')}")
            is_proxy = Fore.RED + "نعم" if geo_data.get('proxy') else Fore.GREEN + "لا"
            print(Fore.WHITE + f"  استخدام وكيل (Proxy/VPN): {is_proxy}")
            print(Fore.CYAN + "---------------------------------------------")
        else:
            print(Fore.RED + f"[!] تعذر جلب تفاصيل الموقع الجغرافي لـ {target_ip}.")
    except requests.exceptions.RequestException:
        print(Fore.RED + "[!] خطأ في الاتصال بخدمة الموقع الجغرافي (الطريقة الثانية).")
    print(Fore.BLUE + "--- نهاية التتبع المتقدم ---")
    time.sleep(2)


# --- القوائم (Menus) ---

def print_main_menu():
    print_logo()
    print(Fore.CYAN + "[ اختر أداة للتشغيل !!]")
    
    # الأدوات الأساسية (1-17)
    print(Fore.GREEN + "[1] Web Login Tester (وهمي)")
    print(Fore.MAGENTA + "[2] Spam Report Simulator (وهمي)")
    print(Fore.MAGENTA + "[3] Wi-Fi Monitor (وهمي)")
    print(Fore.BLUE + Style.BRIGHT + "[4] Privacy Mode (تشغيل/إيقاف Tor - وهمي)")
    print(Fore.CYAN + "[5] File Cleanup (تنظيف مؤقت - وهمي)")
    print(Fore.CYAN + "[6] Public IP Info (معلومات IP العام)")
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.YELLOW + "[7] Port Scanner (وهمي)")
    print(Fore.YELLOW + "[8] Web Header Analyzer (وهمي)")
    print(Fore.YELLOW + "[9] Local IP Finder (وهمي)")
    print(Fore.YELLOW + "[10] Banner Grabbing (وهمي)")
    print(Fore.YELLOW + "[11] Subdomain Scanner (وهمي)")
    print(Fore.YELLOW + "[12] Basic Hash Cracker (MD5 - وهمي)")
    print(Fore.YELLOW + "[13] Robots.txt Analyzer (وهمي)")
    print(Fore.YELLOW + "[14] OSINT Investigator (المحقق - وهمي)")
    print(Fore.YELLOW + "[15] Whois Lookup")
    print(Fore.YELLOW + "[16] Traceroute (تتبع المسار - وهمي)")
    print(Fore.BLUE + Style.BRIGHT + "[17] IP Geolocation (تتبع الموقع - الطريقة الأولى)") 
    print(Fore.RED + "-------------------------------------------------------")
    
    # الخيار الجديد للمزيد
    print(Fore.YELLOW + Style.BRIGHT + "[18] المزيد من الأدوات (18-35)") 
    
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.RED + "[36] خروج") 
    try:
        choice = input(Fore.YELLOW + ">>> إدخال الخيار: ")
        return choice
    except:
        return '36'


def print_advanced_menu():
    print_logo()
    print(Fore.CYAN + "[ اختر أداة متقدمة للتشغيل (18-35) !!]")
    print(Fore.RED + "-------------------------------------------------------")
    
    # أدوات القائمة الفرعية (18-35)
    print(Fore.BLUE + Style.BRIGHT + "[18] Reverse DNS Lookup (وهمي)")
    print(Fore.BLUE + Style.BRIGHT + "[19] Ping Host (وهمي)")
    print(Fore.MAGENTA + "[20] Shodan Search (يتطلب API - وهمي)")
    print(Fore.MAGENTA + "[21] DNS Records Enumerator (وهمي)")
    print(Fore.MAGENTA + "[22] Directory Fuzzer (وهمي)")
    print(Fore.MAGENTA + "[23] HTTP Method Tester (وهمي)")
    print(Fore.MAGENTA + "[24] MAC Address Vendor Lookup (وهمي)")
    print(Fore.MAGENTA + "[25] Password Strength Checker (وهمي)")
    print(Fore.MAGENTA + "[26] Nmap Script Runner (محاكاة)")
    print(Fore.MAGENTA + "[27] Proxy/VPN Detector (محاكاة)")
    print(Fore.MAGENTA + "[28] Fake Email Generator (وهمي)")
    print(Fore.MAGENTA + "[29] File Metadata Extractor (وهمي)")
    print(Fore.MAGENTA + "[30] Reverse IP Domain Check (وهمي)")
    print(Fore.MAGENTA + "[31] URL Shortener Detector (وهمي)")
    print(Fore.MAGENTA + "[32] Full System Info (وهمي)")
    
    # الميزات المضافة حديثاً
    print(Fore.YELLOW + Style.BRIGHT + "[33] Device Info Collector (معلومات الجهاز الأخلاقية)") 
    print(Fore.BLUE + Style.BRIGHT + "[34] Advanced Geo-IP (تتبع متقدم + ISP - الطريقة الثانية)")
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.GREEN + "[35] العودة للقائمة الرئيسية")
    print(Fore.RED + "[36] خروج")
    
    try:
        choice = input(Fore.YELLOW + ">>> إدخال الخيار (18-36): ")
        return choice
    except:
        return '36'


# --- الدالة الرئيسية (Main Logic) ---

def main():
    while True:
        main_choice = print_main_menu()
        
        # خيارات القائمة الرئيسية (1-17)
        if main_choice == '1':
            web_login_tester()
        elif main_choice == '2' or main_choice == '3' or main_choice == '4' or main_choice == '5':
            placeholder_function(f"الأداة رقم {main_choice}")
        elif main_choice == '6':
            public_ip_info()
        elif main_choice in [str(i) for i in range(7, 15)] or main_choice == '16':
            placeholder_function(f"الأداة رقم {main_choice}")
        elif main_choice == '15':
            whois_lookup()
        elif main_choice == '17':
            ip_geolocation()
        
        # خيار القائمة الفرعية
        elif main_choice == '18':
            while True:
                advanced_choice = print_advanced_menu()
                
                if advanced_choice == '35': # العودة للقائمة الرئيسية
                    break
                elif advanced_choice == '36': # خروج
                    print(Fore.YELLOW + "\n[!] خروج من أداة ZERO. إلى اللقاء!")
                    sys.exit(0)
                
                # تنفيذ أدوات القائمة الفرعية
                elif advanced_choice == '33':
                    device_info_collector()
                elif advanced_choice == '34':
                    advanced_geo_ip()
                elif advanced_choice in [str(i) for i in range(18, 33)]:
                    placeholder_function(f"الأداة رقم {advanced_choice}")
                else:
                    print(Fore.RED + "[!] خيار غير صالح. يرجى المحاولة مرة أخرى.")
                    time.sleep(1)
        
        # خيار الخروج
        elif main_choice == '36':
            print(Fore.YELLOW + "\n[!] خروج من أداة ZERO. إلى اللقاء!")
            sys.exit(0)
            
        else:
            print(Fore.RED + "[!] خيار غير صالح. يرجى المحاولة مرة أخرى.")
            time.sleep(1)

if __name__ == "__main__":
    main()
