import sys
import time
import subprocess
import os 
import socket 
import hashlib 
import random 
from concurrent.futures import ThreadPoolExecutor

try:
    # محاولة استيراد المكتبات الضرورية
    import requests
    from colorama import Fore, Style, init
    import whois 
    import psutil # <--- المكتبة الجديدة
    
    init(autoreset=True) 

except ImportError:
    # رسالة خطأ تظهر إذا كانت المكتبات غير مثبتة
    print("\n" + Fore.RED + "=============================================")
    print(Fore.RED + Style.BRIGHT + "[!] خطأ: المكتبات الأساسية غير مثبتة!")
    print(Fore.YELLOW + "[!] يرجى تنفيذ الأوامر التالية ثم إعادة تشغيل الأداة:")
    print(Fore.CYAN + "=============================================")
    print(Fore.WHITE + "    sudo apt install python3-requests python3-colorama -y")
    print(Fore.WHITE + "    pip install python-whois psutil") # <--- تحديث الأمر
    print(Fore.CYAN + "=============================================")
    sys.exit(1)

# تصميم الشعار الجديد: ZERO
def print_logo():
    # ... (الشعار يبقى كما هو) ...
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
    
    # ... (خيارات 1-16 تبقى كما هي) ...
    # ... (خيارات 17-32 تبقى كما هي) ...
    
    print(Fore.GREEN + "[1] Web Login Tester (تخمين كلمات السر - حقيقي)")
    # ... (إلى الخيار 32) ...
    # الأدوات الإضافية الجديدة (بناءً على طلبك: تتبع وميزات إضافية)
    print(Fore.BLUE + Style.BRIGHT + "[17] IP Geolocation (تتبع IP مباشر)") 
    # ... (إلى الخيار 32) ...
    print(Fore.MAGENTA + "[32] Full System Info (معلومات نظام كالي)")

    print(Fore.RED + "-------------------------------------------------------")
    # الخيار الجديد المضاف بناءً على طلبك (معلومات الجهاز الأخلاقية)
    print(Fore.YELLOW + Style.BRIGHT + "[33] Device Info Collector (معلومات الجهاز الأساسية - NEW)") 
    print(Fore.RED + "-------------------------------------------------------")
    print(Fore.RED + "[34] خروج")
    try:
        choice = input(Fore.YELLOW + ">>> إدخال الخيار: ")
        return choice
    except:
        return '34'

# --- الدوال القديمة (1-32) تم حذفها للاختصار ---

# دالة جديدة (33): Device Info Collector
def device_info_collector():
    print(Fore.YELLOW + Style.BRIGHT + "\n--- [ 33 ] Device Info Collector (معلومات الجهاز الأساسية) ---")
    
    info = {}
    
    # 1. جلب اسم الجهاز و النظام
    info['Hostname'] = socket.gethostname()
    info['OS_Release'] = os.uname().sysname + " " + os.uname().release
    
    # 2. جلب IP المحلي
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80)) 
        info['Local_IP'] = s.getsockname()[0]
        s.close()
    except:
        info['Local_IP'] = "N/A"
        
    # 3. جلب IP العام
    try:
        response = requests.get('https://api64.ipify.org?format=json', timeout=5)
        info['Public_IP'] = response.json().get('ip', 'N/A')
    except:
        info['Public_IP'] = "N/A (فشل الاتصال)"

    # 4. معلومات الذاكرة والمساحة
    disk_usage = psutil.disk_usage('/')
    info['Total_Disk'] = f"{disk_usage.total / (1024**3):.2f} GB"
    info['Free_Disk'] = f"{disk_usage.free / (1024**3):.2f} GB"

    # 5. معلومات البطارية (لنظام اللابتوب)
    try:
        battery = psutil.sensors_battery()
        if battery:
            info['Battery_Percent'] = f"{battery.percent}%"
            info['Battery_Status'] = "Charging" if battery.power_plugged else "Discharging"
        else:
            info['Battery_Percent'] = "N/A (جهاز مكتبي)"
    except:
        info['Battery_Percent'] = "N/A (خطأ في قراءة psutil)"
    
    
    # 6. رسائل محاكاة بسيطة (تظهر معلومات الجهاز فقط)
    info['Simple_Message_1'] = "تم تجميع معلومات الجهاز بنجاح."
    info['Simple_Message_2'] = f"النظام قيد التشغيل: {info['OS_Release']}"

    
    # عرض وطباعة المعلومات
    print(Fore.GREEN + "\n[+] تم تجميع المعلومات الأساسية للجهاز:")
    print(Fore.CYAN + "-------------------------------------------------------")
    for key, value in info.items():
        print(Fore.WHITE + f"  {key.replace('_', ' ').title()}: {value}")
    print(Fore.CYAN + "-------------------------------------------------------")
    
    # حفظ في ملف (محاكاة لعملية السحب المطلوبة)
    file_name = f"device_info_{info['Hostname']}.txt"
    try:
        with open(file_name, 'w') as f:
            for key, value in info.items():
                f.write(f"{key.replace('_', ' ').title()}: {value}\n")
        print(Fore.GREEN + f"[+] تم حفظ المعلومات في الملف: {file_name}")
    except Exception as e:
        print(Fore.RED + f"[!] فشل حفظ الملف: {e}")

    print(Fore.YELLOW + "--- نهاية Device Info Collector ---")


# الدالة الرئيسية
def main():
    while True:
        choice = print_menu()
        
        # ... (جميع الخيارات 1-32 هنا) ...
        
        # --- الخيارات الجديدة ---
        if choice == '33':
            device_info_collector()
        elif choice == '34':
            print(Fore.YELLOW + "\n[!] خروج من أداة ZERO. إلى اللقاء!")
            sys.exit(0)
        else:
            print(Fore.RED + "[!] خيار غير صالح. يرجى المحاولة مرة أخرى.")

if __name__ == "__main__":
    main()
