"""Urdu (اردو) translations of the programme content.

Keys are stable identifiers (track key, module slug, week number, English course title, ...),
so the English content in content.py stays the source of truth. Each value is merged into the
API response as a field with an _ur suffix (for example title -> title_ur).

Topic lists, lab tasks and evidence text remain in English for now.
"""

TRACKS = {
    "it_os": {"title": "آئی ٹی اور آپریٹنگ سسٹم", "audience": "شروع کرنے والوں کے لیے",
              "summary": "کمپیوٹر، آپریٹنگ سسٹم اور صارف اکاؤنٹس بنیادی سطح سے ہارڈننگ اور فارنزک شواہد تک۔"},
    "networking": {"title": "نیٹ ورکنگ", "audience": "ہر سیکیورٹی کردار کی بنیاد",
                   "summary": "ایڈریسنگ، روٹنگ، بنیادی سروسز اور محفوظ آرکیٹیکچر، ہوم نیٹ ورک سے زیرو ٹرسٹ ڈیزائن تک۔"},
    "soc": {"title": "SOC تجزیہ کار", "audience": "ہدف کردار: Tier 1 سے Tier 2 تجزیہ کار",
            "summary": "مانیٹر کریں، ٹرائیج کریں، تحقیق کریں اور ہنٹ کریں۔ خام لاگز کو تصدیق شدہ واقعات اور واضح فیصلوں میں بدلیں۔"},
    "sec_eng": {"title": "سیکیورٹی انجینئر", "audience": "ہدف کردار: کنٹرولز بنانے اور چلانے والے انجینئر",
                "summary": "محفوظ آرکیٹیکچر، شناخت، کلاؤڈ، محفوظ کوڈ اور کوڈ کے طور پر ڈیٹیکشن انجینئرنگ۔"},
    "grc": {"title": "GRC ماہر", "audience": "ہدف کردار: گورننس، رسک اور تعمیل",
            "summary": "رسک، پالیسی، فریم ورکس، آڈٹ شواہد اور کاروباری تسلسل، پاکستان کے ریگولیٹری تناظر سمیت۔"},
}

MODULES = {
    "foundations": {"title": "سائبر سیکیورٹی کی بنیادیں",
                    "extended": "ورکنگ لیب، خطرات کا منظرنامہ، اور وہ عادات (پاس ورڈز، ڈیٹا کی ہینڈلنگ، پالیسی آگاہی) جو ہر سیکیورٹی پیشہ ور کو درکار ہیں۔"},
    "networking": {"title": "نیٹ ورکنگ کی بنیادیں، آلات اور کنفیگریشن",
                   "extended": "عملی نیٹ ورکنگ بنیاد سے شروع ہوتی ہے اور ایک کثیر LAN نیٹ ورک کی تعمیر پر ختم ہوتی ہے جسے آپ خود ڈیزائن، کنفیگر اور دستاویزی شکل دیں گے۔"},
    "defense": {"title": "نیٹ ورک ڈیفنس",
                "extended": "دفاعی نقطہ نظر: شناخت، فلٹر، خفیہ کاری اور ردعمل۔"},
    "pentest": {"title": "اخلاقی ہیکنگ اور پین ٹیسٹنگ",
                "extended": "تحریری دائرہ کار کے اندر مجاز حملہ آوری کی مشق، اور ہمیشہ واضح رپورٹنگ۔"},
    "automation": {"title": "آٹومیشن اور سیکیورٹی اسکرپٹنگ",
                   "extended": "بار بار ہونے والے سیکیورٹی کام کو قابل اعتماد، قابلِ جائزہ اسکرپٹس میں بدلیں۔"},
    "capstone": {"title": "پرپل ٹیم کیپ اسٹون",
                 "extended": "پورے پروگرام کو ایک کلائنٹ کے سامنے پیش کیے جانے والے نتیجے میں یکجا کریں۔"},
}

LESSONS = {
    1: {"title": "بنیادیں اور لینکس لیب"}, 2: {"title": "خطرات، OSINT، ڈیٹا تحفظ اور PTA"},
    3: {"title": "OSI اور TCP/IP"}, 4: {"title": "IPv4 سب نیٹنگ"}, 5: {"title": "IPv6 اور DHCP"},
    6: {"title": "DNS اور ARP"}, 7: {"title": "TCP، UDP اور پورٹس"}, 8: {"title": "وائرلیس"},
    9: {"title": "خرابی کا سراغ لگانا"}, 10: {"title": "سوئچ کنفیگریشن"},
    11: {"title": "راؤٹر کنفیگریشن اور روٹنگ"}, 12: {"title": "آلات، OS اور اکاؤنٹس کی ہارڈننگ"},
    13: {"title": "نیٹ ورک بلڈ کیپ اسٹون"}, 14: {"title": "MITRE ATT&CK اور تھریٹ انٹیلی جنس"},
    15: {"title": "ACLs اور نیکسٹ جنریشن فائر وال"}, 16: {"title": "کرپٹوگرافی اور کلاؤڈ سیکیورٹی"},
    17: {"title": "SIEM اور الرٹ ٹرائیج (Wazuh)"}, 18: {"title": "انسیڈنٹ رسپانس، تعمیل اور EDR"},
    19: {"title": "پین ٹیسٹ کی حد بندی اور اخلاقیات"}, 20: {"title": "ریکن اور کمزوری اسکیننگ"},
    21: {"title": "نیٹ ورک سروسز کا استحصال"}, 22: {"title": "وائرلیس اور ویب حملے (OWASP)"},
    23: {"title": "استحصال کے بعد اور فارنزکس"}, 24: {"title": "AI کی مدد سے ٹیسٹنگ اور رپورٹنگ"},
    25: {"title": "آٹومیشن اور اسکرپٹنگ (Python)"}, 26: {"title": "پرپل ٹیم کیپ اسٹون"},
}

PHASES = {
    "1-2": {"title": "فیز 1 - بنیادیں", "summary": "لیب سیٹ اپ، خطرات کے عناصر، عام حملے، OSINT اور ڈیٹا تحفظ۔"},
    "3-13": {"title": "فیز 2 - نیٹ ورکنگ کور", "summary": "ہفتہ 3 سے نیٹ ورکنگ پروجیکٹ: ماڈلز، ایڈریسنگ، سروسز، آلات کی کنفیگریشن اور کثیر LAN بلڈ۔"},
    "14-26": {"title": "فیز 3 - دفاع / حملہ / خودکاری", "summary": "دفاعی نگرانی، اخلاقی ہیکنگ، سیکیورٹی کے لیے اسکرپٹنگ، اور پرپل ٹیم کیپ اسٹون۔"},
}

GATES = {
    13: {"text": "نیٹ ورک بلڈ کیپ اسٹون، دو ماڈیول بیجز اور ISC2 CC کے لیے تیاری۔"},
    26: {"text": "ایک کلائنٹ پینل کے سامنے مکمل پین ٹیسٹ رپورٹ پیش کرنا۔"},
}

CAREERS = {
    "SOC Analyst Tier 1": {"title": "SOC تجزیہ کار Tier 1", "summary": "SIEM اور EDR الرٹس دیکھیں، ان کی ٹرائیج کریں، اور حقیقی واقعات کو آگے بڑھائیں۔"},
    "Junior Network Security Administrator": {"title": "جونیئر نیٹ ورک سیکیورٹی ایڈمنسٹریٹر", "summary": "سوئچز، راؤٹرز، فائر والز اور وائرلیس نیٹ ورکس کو کنفیگر اور ہارڈن کریں۔"},
    "Junior Penetration Tester": {"title": "جونیئر پین ٹیسٹر", "summary": "مجاز ٹیسٹس کی منصوبہ بندی کریں، کمزوریاں تلاش اور درجہ بندی کریں، اور انہیں واضح رپورٹ کریں۔"},
    "IT Support (Security Focus)": {"title": "آئی ٹی سپورٹ (سیکیورٹی پر توجہ)", "summary": "صارفین اور آلات کی مدد کریں، اور سیکیورٹی بیس لائنز اور انسیڈنٹ اقدامات لاگو کریں۔"},
    "GRC / Compliance Assistant": {"title": "GRC / تعمیل معاون", "summary": "کنٹرولز کو فریم ورکس سے میچ کریں اور آڈٹ کے لیے شواہد تیار کرنے میں مدد کریں۔"},
}

RESOURCE_TITLES = {
    "Linux command cheat sheet": "لینکس کمانڈز کی فہرست",
    "Threat actors at a glance": "خطرے کے عناصر ایک نظر میں",
    "Subnetting cheat sheet": "سب نیٹنگ کی فہرست",
    "OSI and TCP/IP, side by side": "OSI اور TCP/IP کا موازنہ",
    "Wazuh alert triage checklist": "Wazuh الرٹ ٹرائیج چیک لسٹ",
    "Pen-test report structure": "پین ٹیسٹ رپورٹ کا ڈھانچہ",
    "Secrets handling checklist": "خفیہ معلومات سنبھالنے کی چیک لسٹ",
    "Purple-team exercise plan": "پرپل ٹیم مشق کا منصوبہ",
    "Kali Linux documentation": "Kali Linux دستاویزات",
    "ISC2 Certified in Cybersecurity": "ISC2 سرٹیفائیڈ اِن سائبر سیکیورٹی",
    "Cisco Networking Academy": "Cisco Networking Academy",
    "Wireshark documentation": "Wireshark دستاویزات",
    "Nmap reference guide": "Nmap حوالہ گائیڈ",
    "OWASP Top 10": "OWASP ٹاپ 10",
    "MITRE ATT&CK knowledge base": "MITRE ATT&CK نالج بیس",
    "NIST Cybersecurity Framework": "NIST سائبر سیکیورٹی فریم ورک",
    "Python documentation": "Python دستاویزات",
}

PROJECT_TITLES = {
    "Home Lab & Threat Brief": "ہوم لیب اور خطرے کی بریف",
    "OSINT Exposure Report": "OSINT ایکسپوژر رپورٹ",
    "Subnetting & IP Addressing Plan": "سب نیٹنگ اور IP ایڈریسنگ منصوبہ",
    "Multi-LAN Network Build": "کثیر LAN نیٹ ورک بلڈ",
    "Hardening & Monitoring Pack": "ہارڈننگ اور مانیٹرنگ پیک",
    "Penetration Test Report": "پین ٹیسٹ رپورٹ",
    "Python Log Triage Script": "Python لاگ ٹرائیج اسکرپٹ",
}

# Keyed by the English course title.
COURSES = {
    "How computers work": {"title": "کمپیوٹر کیسے کام کرتے ہیں", "summary": "ہارڈویئر کے حصے، میموری، اسٹوریج، اور سافٹ ویئر ہارڈویئر سے کیسے بات کرتا ہے۔"},
    "Operating system essentials": {"title": "آپریٹنگ سسٹم کے بنیادی اصول", "summary": "OS کیا کرتا ہے: پروسیسز، میموری، فائلیں اور صارفین، Windows، Linux اور macOS میں۔"},
    "Files, users and permissions": {"title": "فائلیں، صارفین اور اجازتیں", "summary": "OS فیصلہ کیسے کرتا ہے کہ کون کیا پڑھ، بدل یا چلا سکتا ہے۔"},
    "Windows for defenders": {"title": "دفاع کاروں کے لیے Windows", "summary": "سروسز، رجسٹری، شیڈیول ٹاسکس اور Event Viewer کو سیکیورٹی کے نقطہ نظر سے دیکھیں۔"},
    "Linux administration": {"title": "Linux ایڈمنسٹریشن", "summary": "روزمرہ انتظام کے لیے systemd، پیکجز، cron اور journald۔"},
    "Active Directory fundamentals": {"title": "Active Directory کی بنیادیں", "summary": "IT اور سیکیورٹی عملے کے لیے ڈومینز، OUs، Group Policy اور تصدیق کا عمل۔"},
    "Process, memory and privilege internals": {"title": "پروسیس، میموری اور اختیارات کی اندرونی ساخت", "summary": "پروسیسز کیسے بنتے ہیں، میموری کیسے میپ ہوتی ہے، اور حملہ آور کیا غلط استعمال کرتے ہیں۔"},
    "Operating system hardening": {"title": "آپریٹنگ سسٹم ہارڈننگ", "summary": "Windows اور Linux کو تسلیم شدہ بیس لائنز اور لازمی رسائی کنٹرولز سے محفوظ بنائیں۔"},
    "Forensic artefacts across operating systems": {"title": "آپریٹنگ سسٹمز میں فارنزک شواہد", "summary": "Windows اور Linux اپنے واقعات کہاں درج کرتے ہیں، اور انہیں محفوظ طریقے سے کیسے جمع کریں۔"},
    "What a network is": {"title": "نیٹ ورک کیا ہے", "summary": "ڈیوائسز، میڈیا اور ایڈریسز جو کمپیوٹرز کو آپس میں بات کرنے دیتے ہیں، گھر کے وائی فائی سے انٹرنیٹ تک۔"},
    "Everyday network tools": {"title": "روزمرہ کے نیٹ ورک ٹولز", "summary": "ping، traceroute اور ipconfig/ip: کنکشن کی تشخیص کے پہلے کمانڈز۔"},
    "Home and office network anatomy": {"title": "گھر اور دفتر کے نیٹ ورک کی ساخت", "summary": "ایک چھوٹا نیٹ ورک کیسے بنتا ہے، اور سیکیورٹی کہاں سے شروع ہوتی ہے۔"},
    "Subnetting and VLANs": {"title": "سب نیٹنگ اور VLANs", "summary": "نیٹ ورکس کو سب نیٹس میں تقسیم کرنا اور VLANs سے ٹریفک کو الگ کرنا۔"},
    "Routing and switching in practice": {"title": "عملی روٹنگ اور سوئچنگ", "summary": "ڈیوائسز اور نیٹ ورکس کے درمیان ٹریفک کیسے آگے بڑھتا ہے۔"},
    "DNS, DHCP and NAT": {"title": "DNS، DHCP اور NAT", "summary": "وہ تین سروسز جو نیٹ ورک کو کارآمد بناتی ہیں، اور ان کی ناکامی کیسے ہوتی ہے۔"},
    "Firewalls and segmentation": {"title": "فائر وال اور سیگمینٹیشن", "summary": "اسٹیٹ فل فائر والز کے ذریعے زونز کے درمیان ٹریفک کنٹرول کرنا۔"},
    "Routing protocols and routing security": {"title": "روٹنگ پروٹوکولز اور روٹنگ سیکیورٹی", "summary": "OSPF اور BGP راستے کیسے بناتے ہیں، اور route hijacks کیسے ہوتے ہیں۔"},
    "TLS, certificates and PKI": {"title": "TLS، سرٹیفکیٹس اور PKI", "summary": "خفیہ سیشن کیسے قائم ہوتے ہیں، اور اعتماد کہاں ٹوٹ سکتا ہے۔"},
    "Advanced packet analysis": {"title": "جدید پیکٹ تجزیہ", "summary": "Wireshark میں ٹریفک پڑھ کر خرابیاں اور حملے تلاش کرنا۔"},
    "Zero trust network architecture": {"title": "زیرو ٹرسٹ نیٹ ورک آرکیٹیکچر", "summary": "ایسے نیٹ ورکس ڈیزائن کرنا جو پیری میٹر پر بھروسہ کرنے کے بجائے ہر درخواست کی تصدیق کریں۔"},
    "SOC roles and workflow": {"title": "SOC کے کردار اور ورک فلو", "summary": "Security Operations Centre کیسے چلتا ہے: ٹائرز، شفٹس، ٹکٹس اور اضافہ۔"},
    "Log sources and event context": {"title": "لاگ ذرائع اور واقعے کا سیاق", "summary": "سب سے اہم لاگز، اور ان میں نارمل کیسا نظر آتا ہے۔"},
    "Alert basics and false positives": {"title": "الرٹ کی بنیادیں اور غلط مثبت", "summary": "الرٹس کیوں فائر ہوتے ہیں، اور شور کو خطرے سے کیسے الگ کریں۔"},
    "Phishing and email triage": {"title": "فشنگ اور ای میل ٹرائیج", "summary": "فشنگ پہچاننا اور رپورٹ کی گئی ای میلز کو محفوظ طریقے سے سنبھالنا۔"},
    "SIEM queries and correlation": {"title": "SIEM کوئریز اور کوریلیشن", "summary": "واقعات کو تلاش اور جوڑ کر جواب دینا کہ \"کیا ہوا؟\""},
    "Malware triage basics": {"title": "میلویئر ٹرائیج کی بنیادیں", "summary": "مشتبہ فائلوں کا ابتدائی تجزیہ، بغیر غیر محفوظ طریقے سے چلائے۔"},
    "Endpoint detection and response": {"title": "اینڈ پوائنٹ ڈیٹیکشن اور ردعمل", "summary": "EDR ٹیلی میٹری سے process trees، نیٹ ورک سرگرمی اور روک تھام کے اقدامات دیکھنا۔"},
    "Vulnerability alert handling": {"title": "کمزوری کے الرٹس کو سنبھالنا", "summary": "اسکینر کے نتائج کو ترجیحی، ذمہ دار مرمتی کاموں میں بدلنا۔"},
    "Threat hunting with ATT&CK": {"title": "ATT&CK کے ساتھ تھریٹ ہنٹنگ", "summary": "ایسے حملہ آور رویے کی فعال تلاش جو الرٹس سے چھوٹ جاتے ہیں۔"},
    "Incident handling and escalation": {"title": "انسیڈنٹ ہینڈلنگ اور اضافہ", "summary": "ڈیٹیکشن سے لیسن لرنڈ تک ایک انسیڈنٹ چلانا۔"},
    "SOC metrics and automation": {"title": "SOC میٹرکس اور آٹومیشن", "summary": "SOC کی کارکردگی ناپنا اور SOAR پلے بکس سے بار بار کے کام خودکار کرنا۔"},
    "Applied threat intelligence": {"title": "عملی تھریٹ انٹیلی جنس", "summary": "انٹیلی جنس سے ڈیٹیکشن اور دفاع کو ترجیح دینا۔"},
    "Security principles and design": {"title": "سیکیورٹی کے اصول اور ڈیزائن", "summary": "محفوظ نظاموں کے اصول: کم سے کم اجازت، گہرا دفاع، محفوظ ڈیفالٹس۔"},
    "Identity and access management": {"title": "شناخت اور رسائی کا انتظام", "summary": "تصدیق، MFA، سنگل سائن آن اور رسائی کے جائزے۔"},
    "Secure configuration and encryption basics": {"title": "محفوظ کنفیگریشن اور خفیہ کاری کی بنیادیں", "summary": "نظاموں کو معلوم محفوظ حالت میں رکھنا، اور خفیہ کاری درست طریقے سے استعمال کرنا۔"},
    "Network security architecture": {"title": "نیٹ ورک سیکیورٹی آرکیٹیکچر", "summary": "محفوظ ریموٹ رسائی کے ساتھ سیگمینٹڈ اور مانیٹرڈ نیٹ ورکس۔"},
    "Cloud security configuration": {"title": "کلاؤڈ سیکیورٹی کنفیگریشن", "summary": "کلاؤڈ اکاؤنٹس، شناخت، اسٹوریج اور لاگنگ کو محفوظ بنانا۔"},
    "Secure coding and code review": {"title": "محفوظ کوڈنگ اور کوڈ ریویو", "summary": "ریلیز سے پہلے کوڈ کی عام خامیاں تلاش کر کے انہیں درست کرنا۔"},
    "Container and endpoint hardening": {"title": "کنٹینر اور اینڈ پوائنٹ ہارڈننگ", "summary": "جدید اسٹیکس میں ورک لوڈز اور اینڈ پوائنٹس کو محفوظ بنانا۔"},
    "Threat modelling": {"title": "تھریٹ ماڈلنگ", "summary": "تعمیر سے پہلے ڈیزائن سطح کے خطرات کو منظم طریقے سے تلاش کرنا۔"},
    "Detection engineering as code": {"title": "کوڈ کے طور پر ڈیٹیکشن انجینئرنگ", "summary": "ڈیٹیکشنز کو سافٹ ویئر کی طرح لکھنا، جانچنا اور ورژن کرنا۔"},
    "Secure SDLC and DevSecOps": {"title": "محفوظ SDLC اور DevSecOps", "summary": "ڈیلیوری پائپ لائنز میں سیکیورٹی شامل کرنا، بغیر ہر ریلیز روکے۔"},
    "Zero trust engineering at scale": {"title": "بڑے پیمانے پر زیرو ٹرسٹ انجینئرنگ", "summary": "شناخت پر مبنی رسائی، ڈیوائس پوسچر اور لچکدار آرکیٹیکچر۔"},
    "Risk basics": {"title": "رسک کی بنیادیں", "summary": "رسک کی شناخت، جائزہ اور سادہ زبان میں ریکارڈنگ۔"},
    "Policies, standards and controls": {"title": "پالیسیاں، معیارات اور کنٹرولز", "summary": "گورننس دستاویزات کیسے جڑتی ہیں، اور کنٹرولز کیسے ثابت کرتے ہیں کہ وہ کام کرتے ہیں۔"},
    "Governance and accountability": {"title": "گورننس اور جوابدہی", "summary": "سیکیورٹی گورننس کیوں ضروری ہے، اور کون کس چیز کا ذمہ دار ہے۔"},
    "Privacy and data protection basics": {"title": "رازداری اور ڈیٹا تحفظ کی بنیادیں", "summary": "مشترکہ فریم ورکس کے تحت ذاتی ڈیٹا کی ذمہ دارانہ ہینڈلنگ۔"},
    "NIST CSF in practice": {"title": "عملی NIST CSF", "summary": "فریم ورک کے فنکشنز سے سیکیورٹی پروگرام کا جائزہ اور بہتری۔"},
    "ISO/IEC 27001 and the ISMS": {"title": "ISO/IEC 27001 اور ISMS", "summary": "معلومات کی سیکیورٹی کا مینجمنٹ سسٹم اور آڈٹ اسے کیسے پرکھتے ہیں۔"},
    "Pakistan's cyber regulatory context": {"title": "پاکستان کا سائبر ریگولیٹری تناظر", "summary": "پاکستان کی قومی سائبر سیکیورٹی پالیسی اور PTA و PISF فریم ورکس کے موضوعات۔ یہ صرف موضوعات کا خلاصہ ہے: ہمیشہ موجودہ سرکاری متن دیکھیں۔"},
    "Third-party and vendor risk": {"title": "تھرڈ پارٹی اور وینڈر رسک", "summary": "ایسے سپلائرز کا جائزہ جو آپ کا ڈیٹا یا سسٹمز سنبھالتے ہیں۔"},
    "Audit readiness and evidence": {"title": "آڈٹ کی تیاری اور شواہد", "summary": "کنٹرولز اور ریکارڈز تیار رکھنا تاکہ آڈٹ یادداشت کے بجائے شواہد پر پاس ہو۔"},
    "Business continuity and resilience": {"title": "کاروباری تسلسل اور لچک", "summary": "اہم خدمات کو چالو رکھنا اور طے شدہ حدوں میں بحالی۔"},
    "Risk quantification and board reporting": {"title": "رسک کی مقدار اور بورڈ رپورٹنگ", "summary": "قائدین کے لیے سائبر رسک کو رقم اور امکان میں ظاہر کرنا۔"},
    "Compliance programme management": {"title": "تعمیل پروگرام کا انتظام", "summary": "بدلتے قواعد اور فریم ورکس کے ساتھ تعمیل پروگرام کو جدید رکھنا۔"},
}

# ------------------------------------------------------- OSINT (added)

TRACKS["osint"] = {"title": "OSINT اور ڈارک ویب انٹیلی جنس",
                   "audience": "تفتیش کار، SOC اور تھریٹ انٹیلی جنس تجزیہ کار",
                   "summary": "عوامی معلومات کو قانونی اور اخلاقی طور پر جمع اور تصدیق کرنا: سرچ مہارت سے ڈارک ویب تھریٹ ریسرچ تک۔"}

COURSES.update({
    "OSINT fundamentals": {"title": "OSINT کی بنیادیں", "summary": "OSINT کیا ہے، قانونی اور اخلاقی حدود، اور تحقیق کی منصوبہ بندی کیسے کریں۔"},
    "Search engines and public records": {"title": "سرچ انجن اور عوامی ریکارڈ", "summary": "جدید سرچ آپریٹرز، پبلک رجسٹریز اور آرکائیوز جو ظاہر کرتے ہیں کہ ادارے کیا شائع کرتے ہیں۔"},
    "OSINT tools in practice": {"title": "عملی OSINT ٹولز", "summary": "Maltego، theHarvester اور SpiderFoot سے افراد، ڈومینز اور انفراسٹرکچر کا نقشہ بنانا۔"},
    "Social media and image intelligence": {"title": "سوشل میڈیا اور تصویری انٹیلی جنس", "summary": "سوشل میڈیا اور تصاویر سے شناخت، مقام اور ٹائم لائن کی تصدیق۔"},
    "Dark web OSINT (safe, legal research)": {"title": "ڈارک ویب OSINT (محفوظ، قانونی تحقیق)", "summary": "محققین ڈارک ویب پر لیک ہونے والے ڈیٹا اور خطرات کی نگرانی کیسے کرتے ہیں، محفوظ اور قانون کے دائرے میں۔"},
    "Threat actor profiling with OSINT": {"title": "OSINT سے تھریٹ ایکٹر پروفائلنگ", "summary": "انفراسٹرکچر، ہینڈلز اور TTPs کو جوڑ کر ڈیفینڈرز کے لیے ایکٹر پروفائل بنانا۔"},
})

# ------------------------------------------------------- GitHub track and signatory (added)

TRACKS["github"] = {"title": "GitHub برائے سیکیورٹی",
                    "audience": "سیکیورٹی پورٹ فولیو بنانے والے ہر شخص کے لیے",
                    "summary": "Git اور GitHub کو سیکیورٹی پیشہ ور کی طرح استعمال کریں: ورژن کنٹرول، محفوظ ریپوزٹری، خودکار سیکیورٹی چیک اور عوامی پورٹ فولیو۔"}

COURSES.update({
    "Git and GitHub basics": {"title": "Git اور GitHub کی بنیادیں", "summary": "ورژن کنٹرول، ریپوزٹری، کمٹس، برانچز اور پull requests۔"},
    "Secure repository setup": {"title": "محفوظ ریپوزٹری سیٹ اپ", "summary": "ریپوزٹریز کو لیک ہونے والے راز اور غیر محفوظ ڈیفالٹس سے بچانا۔"},
    "GitHub security features": {"title": "GitHub کی سیکیورٹی خصوصیات", "summary": "Dependabot، سیکرٹ سکیننگ، کوڈ سکیننگ اور سیکیورٹی ایڈوائزریز۔"},
    "Automating checks with GitHub Actions": {"title": "GitHub Actions سے خودکار چیکس", "summary": "ہر push پر ٹیسٹس اور سیکیورٹی اسکینرز خودکار چلانا۔"},
    "Secure software supply chain": {"title": "محفوظ سافٹ ویئر سپلائی چین", "summary": "آپ کے کوڈ کی انحصار کی اشیاء کو پن، سائن اور تصدیق کرنا۔"},
    "Portfolio publishing with GitHub Pages": {"title": "GitHub Pages پر پورٹ فولیو شائع کرنا", "summary": "ریپوزٹری سے پیشہ ورانہ پورٹ فولیو سائٹ محفوظ طریقے سے شائع کرنا۔"},
})

SIGNATORY_UR = {"title": "چیف ایگزیکٹو آفیسر", "organisation": "Eclipox"}
