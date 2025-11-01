import sys
import time
import subprocess
import os 
import socket 
import hashlib 
import random 
import platform 
import ipaddress
from concurrent.futures import ThreadPoolExecutor

try:
    # المكتبات الأساسية
    import requests
    from colorama import Fore, Style, init
    import whois 
    import psutil # للميزة 33
    
    init(autoreset=True) 

except ImportError:
    print("\n" + Fore.RED + "=============================================")
    print(Fore.RED + Style.BRIGHT + "[!] خطأ: المكتبات الأساسية غير مثبتة!")
    print(Fore.YELLOW + "[!] يرجى تنفيذ الأمر التالي ثم إعادة تشغيل الأداة:")
    print(Fore.CYAN + "=============================================")
    print(Fore.WHITE + "    pip install requests colorama python-whois psutil --break-system-packages") 
    print(Fore.CYAN + "=============================================")
    sys.exit(1)

# تصميم الشعار (تم إصلاح خطأ 'invalid escape sequence')
def print_logo():
    print(Fore.RED + Style.BRIGHT + "=======================================================")
    print(Fore.YELLOW + Style.BRIGHT + "   ______  ______ ______ ______ ")
    print(Fore.RED + Style.BRIGHT + r"  / ____/ / ____// __ \ / ____/")
    print(Fore.CYAN + Style.BRIGHT + r" / / __  / / __ / / / / / __  ")
    print(Fore.YELLOW + Style.BRIGHT + r"/ // / / // // // / // /  ")
    print(Fore.RED + Style.BRIGHT + r"// \/ \/ \_/   ")
    print(Fore.RED + Style.BRIGHT + "=======================================================")
    print(Fore.YELLOW + Style.BRIGHT + "            [ أداة الحماية و الإستعلام ]")
    print(Fore.RED + Style.BRIGHT + "=======================================================")

# --- دوال الأدوات الحقيقية ---

# دالة وهمية للوظائف غير المكتوبة بعد
def placeholder_function(tool_name):
    print(Fore.RED + Style.BRIGHT + f"\n[!] الأداة {tool_name} قيد التطوير أو غير مدعومة بالكامل.")
    print(Fore.YELLOW + "[*] ستعود للقائمة الرئيسية خلال 3 ثوان...")
    time.sleep(3)

# 6. Public IP Info (حقيقي)
def public_ip_info():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 6 ] Public IP Info ---")
    try:
        response = requests.get('https://api64.ipify.org?format=json', timeout=5)
        ip = response.json().get('ip')
        print(Fore.GREEN + f"[+] عنوان IP العام: {ip}")
    except requests.exceptions.RequestException:
        print(Fore.RED + "[!] فشل الاتصال للحصول على IP العام.")
    time.sleep(2)

# 9. Local IP Finder (حقيقي)
def local_ip_finder():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 9 ] Local IP Finder ---")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80)) 
        local_ip = s.getsockname()[0]
        s.close()
        print(Fore.GREEN + f"[+] عنوان IP المحلي: {local_ip}")
    except Exception as e:
        print(Fore.RED + f"[!] فشل الحصول على IP المحلي: {e}")
    time.sleep(2)

# 15. Whois Lookup (حقيقي)
def whois_lookup():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 15 ] Whois Lookup ---")
    domain = input(Fore.CYAN + "أدخل النطاق (مثال: google.com): " + Style.RESET_ALL)
    if not domain:
        print(Fore.RED + "[!] لا يمكن ترك الحقل فارغًا.")
        time.sleep(1)
        return
    try:
        w = whois.whois(domain)
        print(Fore.GREEN + "[+] تفاصيل WHOIS:")
        print(Fore.CYAN + "---------------------------------------------")
        for key, value in w.items():
            if value:
                print(Fore.WHITE + f"  {str(key).replace('_', ' ').title()}: {value}")
        print(Fore.CYAN + "---------------------------------------------")
    except Exception as e:
        print(Fore.RED + f"[!] خطأ أثناء الاستعلام: {e}")
    time.sleep(2)

# 16. Traceroute (حقيقي - يعتمد على أمر النظام)
def traceroute_tool():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 16 ] Traceroute ---")
    target = input(Fore.CYAN + "أدخل IP أو النطاق المستهدف: " + Style.RESET_ALL)
    if not target:
        print(Fore.RED + "[!] لا يمكن ترك الحقل فارغًا.")
        time.sleep(1)
        return
    
    # تحديد الأمر المناسب لنظام التشغيل
    command = ['traceroute', target] if platform.system() != "Windows" else ['tracert', target]
    
    try:
        print(Fore.GREEN + f"[*] بدء تتبع المسار إلى {target}...")
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        print(Fore.WHITE + result.stdout)
    except subprocess.TimeoutExpired:
        print(Fore.RED + "[!] انتهت مهلة التتبع.")
    except FileNotFoundError:
        print(Fore.RED + "[!] أمر traceroute/tracert غير موجود. يرجى تثبيته.")
    except Exception as e:
        print(Fore.RED + f"[!] حدث خطأ: {e}")
    time.sleep(2)

# 17. IP Geolocation (حقيقي - الطريقة الأولى)
def ip_geolocation():
    print(Fore.BLUE + Style.BRIGHT + "\n--- [ 17 ] IP Geolocation (تتبع الموقع - الطريقة الأولى) ---")
    target_ip = input(Fore.YELLOW + "أدخل عنوان IP المستهدف: " + Style.RESET_ALL)
    if not target_ip:
        print(Fore.RED + "[!] لا يمكن ترك الحقل فارغًا.")
        time.sleep(1)
        return
    
    try:
        geo_response = requests.get(f'http://ip-api.com/json/{target_ip}', timeout=10)
        geo_data = geo_response.json()
        if geo_data.get('status') == 'success':
            print(Fore.GREEN + "\n[+] تم العثور على التفاصيل:")
            print(Fore.CYAN + "---------------------------------------------")
            print(Fore.WHITE + f"  الدولة: {geo_data.get('country')}")
            print(Fore.WHITE + f"  المدينة: {geo_data.get('city')}")
            print(Fore.WHITE + f"  مزود الخدمة (ISP): {geo_data.get('isp')}")
            print(Fore.CYAN + "---------------------------------------------")
        else:
            print(Fore.RED + f"[!] تعذر جلب الموقع الجغرافي لـ {target_ip}.")
    except requests.exceptions.RequestException:
        print(Fore.RED + "[!] خطأ في الاتصال بخدمة الموقع الجغرافي.")
    time.sleep(2)

# 19. Ping Host (حقيقي - يعتمد على أمر النظام)
def ping_host():
    print(Fore.BLUE + Style.BRIGHT + "\n--- [ 19 ] Ping Host ---")
    target = input(Fore.YELLOW + "أدخل IP أو النطاق المستهدف: " + Style.RESET_ALL)
    if not target:
        print(Fore.RED + "[!] لا يمكن ترك الحقل فارغًا.")
        time.sleep(1)
        return
    
    # تحديد الأمر المناسب لنظام التشغيل (إرسال 4 حزم فقط)
    count_flag = '-c 4' if platform.system() != "Windows" else '-n 4'
    command = ['ping', count_flag, target]
    
    try:
        print(Fore.GREEN + f"[*] بدء اختبار الاتصال بـ {target}...")
        result = subprocess.run(command, capture_output=True, text=True, timeout=10)
        print(Fore.WHITE + result.stdout)
    except subprocess.TimeoutExpired:
        print(Fore.RED + "[!] انتهت مهلة الاتصال (Ping).")
    except FileNotFoundError:
        print(Fore.RED + "[!] أمر ping غير موجود.")
    except Exception as e:
        print(Fore.RED + f"[!] حدث خطأ: {e}")
    time.sleep(2)

# 33. Device Info Collector (حقيقي - معلومات الجهاز الأخلاقية)
def device_info_collector():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 33 ] Device Info Collector (معلومات الجهاز الأخلاقية) ---")
    info = {}
    info['Hostname'] = socket.gethostname()
    info['OS_Release'] = platform.system() + " " + platform.release()
    try: 
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80)) 
        info['Local_IP'] = s.getsockname()[0]
        s.close()
    except:
        info['Local_IP'] = "N/A"
    try: 
        response = requests.get('https://api64.ipify.org?format=json', timeout=5)
        info['Public_IP'] = response.json().get('ip', 'N/A')
    except:
        info['Public_IP'] = "N/A (فشل الاتصال)"
    try: 
        battery = psutil.sensors_battery()
        info['Battery_Percent'] = f"{battery.percent}%" if battery else "N/A (جهاز مكتبي)"
    except:
        info['Battery_Percent'] = "N/A"
    try: 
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

# 34. Advanced Geo-IP (حقيقي - الطريقة الثانية)
def advanced_geo_ip():
    print(Fore.BLUE + Style.BRIGHT + "\n--- [ 34 ] Advanced Geo-IP (تتبع متقدم + ISP - الطريقة الثانية) ---")
    target_ip = input(Fore.YELLOW + "أدخل عنوان IP المستهدف: " + Style.RESET_ALL)
    if not target_ip:
        print(Fore.RED + "[!] لا يمكن ترك الحقل فارغًا.")
        time.sleep(1)
        return
        
    print(Fore.CYAN + f"[*] جلب المعلومات الجغرافية باستخدام خدمة IP-API.com لـ {target_ip}...")
    try:
        api_url = f"http://ip-api.com/json/{target_ip}?fields=status,country,city,regionName,isp,org,mobile,proxy,query"
        geo_response = requests.get(api_url, timeout=10)
        geo_data = geo_response.json()
        if geo_data.get('status') == 'success':
            print(Fore.GREEN + "\n[+] تفاصيل التتبع المتقدم:")
            print(Fore.CYAN + "---------------------------------------------")
            print(Fore.WHITE + f"  الدولة: {geo_data.get('country')}")
            print(Fore.WHITE + f"  المدينة: {geo_data.get('city')}")
            print(Fore.WHITE + f"  مزود الخدمة (ISP): {geo_data.get('isp')}")
            print(Fore.WHITE + f"  المنظمة (Organization): {geo_data.get('org')}")
            is_proxy = Fore.RED + "نعم" if geo_data.get('proxy') else Fore.GREEN + "لا"
            print(Fore.WHITE + f"  استخدام وكيل (Proxy/VPN): {is_proxy}")
            print(Fore.CYAN + "---------------------------------------------")
        else:
            print(Fore.RED + f"[!] تعذر جلب تفاصيل الموقع الجغرافي لـ {target_ip}.")
    except requests.exceptions.RequestException:
        print(Fore.RED + "[!] خطأ في الاتصال بخدمة الموقع الجغرافي (الطريقة الثانية).")
    time.sleep(2)


# --- القوائم (Menus) ---
# (تم الإبقاء على تصميم القوائم كما طلبته: 1-17 أساسية، و 18 قائمة فرعية)

def print_main_menu():
    print_logo()
    print(Fore.CYAN + "[ اختر أداة للتشغيل !!]")
    
    # الأدوات الأساسية (1-17) - تم تغيير بعض الوصف ليعكس الواقع
    print(Fore.GREEN + "[1] Web Login Tester (محاكاة)")
    print(Fore.MAGENTA + "[2] Spam Report Simulator (محاكاة)")
    print(Fore.MAGENTA + "[3] Wi-Fi Monitor (محاكاة)")
    print(Fore.BLUE + Style.BRIGHT + "[4] Privacy Mode (تشغيل/إيقاف Tor - محاكاة)")
    print(Fore.CYAN + "[5] File Cleanup (تنظيف مؤقت - محاكاة)")
    print(Fore.CYAN + "[6] Public IP Info (حقيقي)")
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.YELLOW + "[7] Port Scanner (محاكاة)")
    print(Fore.YELLOW + "[8] Web Header Analyzer (محاكاة)")
    print(Fore.YELLOW + "[9] Local IP Finder (حقيقي)")
    print(Fore.YELLOW + "[10] Banner Grabbing (محاكاة)")
    print(Fore.YELLOW + "[11] Subdomain Scanner (محاكاة)")
    print(Fore.YELLOW + "[12] Basic Hash Cracker (MD5 - محاكاة)")
    print(Fore.YELLOW + "[13] Robots.txt Analyzer (محاكاة)")
    print(Fore.YELLOW + "[14] OSINT Investigator (المحقق - محاكاة)")
    print(Fore.YELLOW + "[15] Whois Lookup (حقيقي)")
    print(Fore.YELLOW + "[16] Traceroute (تتبع المسار - حقيقي)")
    print(Fore.BLUE + Style.BRIGHT + "[17] IP Geolocation (تتبع الموقع - حقيقي)") 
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
    print(Fore.BLUE + Style.BRIGHT + "[18] Reverse DNS Lookup (محاكاة)")
    print(Fore.BLUE + Style.BRIGHT + "[19] Ping Host (حقيقي)")
    print(Fore.MAGENTA + "[20] Shodan Search (يتطلب API - محاكاة)")
    print(Fore.MAGENTA + "[21] DNS Records Enumerator (محاكاة)")
    print(Fore.MAGENTA + "[22] Directory Fuzzer (محاكاة)")
    print(Fore.MAGENTA + "[23] HTTP Method Tester (محاكاة)")
    print(Fore.MAGENTA + "[24] MAC Address Vendor Lookup (محاكاة)")
    print(Fore.MAGENTA + "[25] Password Strength Checker (محاكاة)")
    print(Fore.MAGENTA + "[26] Nmap Script Runner (محاكاة)")
    print(Fore.MAGENTA + "[27] Proxy/VPN Detector (محاكاة)")
    print(Fore.MAGENTA + "[28] Fake Email Generator (محاكاة)")
    print(Fore.MAGENTA + "[29] File Metadata Extractor (محاكاة)")
    print(Fore.MAGENTA + "[30] Reverse IP Domain Check (محاكاة)")
    print(Fore.MAGENTA + "[31] URL Shortener Detector (محاكاة)")
    print(Fore.MAGENTA + "[32] Full System Info (محاكاة)")
    
    # الميزات الحقيقية المضافة حديثاً
    print(Fore.YELLOW + Style.BRIGHT + "[33] Device Info Collector (معلومات الجهاز الأخلاقية - حقيقي)") 
    print(Fore.BLUE + Style.BRIGHT + "[34] Advanced Geo-IP (تتبع متقدم + ISP - حقيقي)")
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
        if main_choice == '1' or main_choice == '2' or main_choice == '3' or main_choice == '4' or main_choice == '5' or main_choice in [str(i) for i in range(7, 9)] or main_choice in [str(i) for i in range(10, 15)]:
            placeholder_function(f"الأداة رقم {main_choice}")
        elif main_choice == '6':
            public_ip_info()
        elif main_choice == '9':
            local_ip_finder()
        elif main_choice == '15':
            whois_lookup()
        elif main_choice == '16':
            traceroute_tool()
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
                elif advanced_choice == '19':
                    ping_host()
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
