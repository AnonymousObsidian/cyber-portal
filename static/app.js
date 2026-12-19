"use strict";

const app = document.getElementById("app");
const S = { me: null, content: null };

/* ------------------------------------------------------ language */

let LANG = "en";
try { LANG = localStorage.getItem("vc_lang") === "ur" ? "ur" : "en"; } catch (_) { /* storage blocked */ }

// Every interface string: [English, Urdu]. Use {name} for values.
const T = {
  footer: ["© 2026 VigilCore Academy · Owned by Eclipox", "© 2026 وِجل کور اکیڈمی · ملکیت Eclipox"],
  brand_sub: ["Academy · Cyber Security", "اکیڈمی · سائبر سیکیورٹی"],
  lang_name: ["اردو", "English"],
  lang_hint: ["Switch to Urdu", "انگریزی میں دیکھیں"],
  topics_en_note: ["", "نکات انگریزی میں ہیں۔"],
  quiz_lang_note: ["Quiz questions and explanations are in English.", "کوئز کے سوالات اور وضاحتیں انگریزی میں ہیں۔"],
  loading: ["Loading...", "لوڈ ہو رہا ہے..."],
  something_wrong: ["Something went wrong", "کچھ غلط ہو گیا"],
  admin_only: ["Admin only", "صرف ایڈمن"],
  admin_only_text: ["You do not have access to this page.", "آپ کے پاس اس صفحے تک رسائی نہیں ہے۔"],
  logout: ["Log out", "لاگ آؤٹ"],
  save: ["Save", "محفوظ کریں"],
  delete: ["Delete", "حذف کریں"],
  cancel: ["Cancel", "منسوخ"],
  submit: ["Submit", "جمع کریں"],
  download: ["Download", "ڈاؤن لوڈ"],
  print_pdf: ["Print or save as PDF", "پرنٹ کریں یا PDF محفوظ کریں"],
  prev_week: ["← Week {n}", "← ہفتہ {n}"],
  next_week: ["Week {n} →", "ہفتہ {n} →"],
  n_of_26: ["Week {n} of 26", "ہفتہ {n} از 26"],
  not_recorded: ["not recorded", "درج نہیں"],
  upcoming: ["upcoming", "آنے والا"],
  not_answered: ["not answered", "جواب نہیں دیا"],
  yes: ["Yes", "ہاں"],
  // auth
  auth_access: ["./access --portal vigilcore", "./access --portal vigilcore"],
  auth_title1: ["VigilCore", "وِجل کور"],
  auth_title2: ["Academy", "اکیڈمی"],
  auth_sub: ["Cyber Security Professional Programme · authorised users only",
    "سائبر سیکیورٹی پروفیشنل پروگرام · صرف مجاز صارفین"],
  auth_kicker: ["> SECURE ACCESS", "> محفوظ رسائی"],
  tab_login: ["LOG IN", "لاگ ان"],
  tab_register: ["REGISTER", "رجسٹر کریں"],
  full_name: ["Full name", "پورا نام"],
  username: ["Username", "صارف نام"],
  password: ["Password", "پاس ورڈ"],
  password_hint: ["Password · 8+ characters", "پاس ورڈ · کم از کم 8 حروف"],
  name_ph: ["Your name", "آپ کا نام"],
  username_ph: ["choose_a_handle", "کوئی_نام_چنیں"],
  create_account: ["Create account →", "اکاؤنٹ بنائیں →"],
  authenticate: ["Authenticate →", "تصدیق کریں →"],
  auth_foot: ["HttpOnly · SameSite session cookies · no tracking", "HttpOnly · SameSite سیشن کوکیز · کوئی ٹریکنگ نہیں"],
  // nav
  nav_dashboard: ["Dashboard", "ڈیش بورڈ"],
  nav_tracks: ["Career Tracks", "کیریئر ٹریکس"],
  nav_modules: ["Modules", "ماڈیولز"],
  nav_weeks: ["Weekly lessons", "ہفتہ وار اسباق"],
  nav_library: ["Library", "لائبریری"],
  nav_projects: ["Projects", "پروجیکٹس"],
  nav_quizzes: ["Quizzes", "کوئزز"],
  nav_assignments: ["Assignments", "اسائنمنٹس"],
  nav_timetable: ["Timetable", "ٹائم ٹیبل"],
  nav_certificate: ["Certificate", "سرٹیفکیٹ"],
  nav_assessment: ["Assessment", "جائزہ"],
  nav_roadmap: ["Roadmap", "روڈ میپ"],
  nav_tools: ["Tools", "ٹولز"],
  nav_certs: ["Certifications", "سرٹیفیکیشنز"],
  nav_careers: ["Careers", "کیریئر"],
  nav_admin: ["Admin Panel", "ایڈمن پینل"],
  nav_settings: ["Account", "اکاؤنٹ"],
  // dashboard
  k_command: ["Command center", "کمانڈ سینٹر"],
  welcome: ["Welcome, {name}", "خوش آمدید، {name}"],
  dash_sub: ["26 weeks · 10–12 hours a week · 6 modules · 5 Cisco badges + ISC2 CC readiness",
    "26 ہفتے · ہفتے میں 10 تا 12 گھنٹے · 6 ماڈیولز · 5 Cisco بیجز + ISC2 CC کی تیاری"],
  st_weeks: ["weeks", "ہفتے"],
  st_modules: ["modules", "ماڈیولز"],
  st_certs: ["certifications", "سرٹیفیکیشنز"],
  st_attendance: ["attendance", "حاضری"],
  your_progress: ["Your progress: {p}%", "آپ کی پیش رفت: {p}%"],
  progress_detail: ["{l}/26 lessons · {m}/6 modules · {c}/6 milestones", "{l}/26 اسباق · {m}/6 ماڈیولز · {c}/6 سنگ میل"],
  next_session: ["Next session", "اگلا سیشن"],
  no_upcoming: ["No upcoming sessions yet.", "ابھی کوئی آنے والا سیشن نہیں۔"],
  notice_board: ["Notice board", "نوٹس بورڈ"],
  nothing_posted: ["Nothing posted yet.", "ابھی کچھ پوسٹ نہیں ہوا۔"],
  // attendance
  attendance: ["Attendance", "حاضری"],
  attended_of: ["attended {a} of {h} sessions held · requirement {r}%", "{h} میں سے {a} سیشنز میں شرکت · تقاضا {r}%"],
  attendance_warn: ["Warning: attendance is below the {r}% requirement.", "انتباہ: حاضری {r}% کے تقاضے سے کم ہے۔"],
  // modules
  k_curriculum: ["Curriculum", "نصاب"],
  modules_title: ["Modules", "ماڈیولز"],
  search_outcomes: ["Search outcomes or tools", "نتائج یا ٹولز تلاش کریں"],
  all_phases: ["All phases", "تمام فیز"],
  phase_n: ["Phase {n}", "فیز {n}"],
  weeks_range: ["Weeks {a}–{b}", "ہفتے {a}–{b}"],
  complete: ["complete", "مکمل"],
  outcomes: ["Outcomes", "نتائج"],
  tools: ["Tools", "ٹولز"],
  training_materials: ["Training materials", "تربیتی مواد"],
  materials_soon: ["Materials coming soon.", "مواد جلد آ رہا ہے۔"],
  reference_links: ["Reference links", "حوالہ جاتی لنکس"],
  mark_complete: ["Mark complete", "مکمل نشان لگائیں"],
  mark_incomplete: ["Mark incomplete", "نامکمل نشان لگائیں"],
  // weeks
  k_syllabus: ["Syllabus", "نصاب کی تفصیل"],
  weekly_title: ["Weekly lessons", "ہفتہ وار اسباق"],
  n_complete: ["{n}/26 complete", "{n}/26 مکمل"],
  learning_topics: ["Learning topics", "سیکھنے کے نکات"],
  hands_on_lab: ["Hands-on lab", "عملی لیب"],
  evidence_submit: ["Evidence to submit", "جمع کرانے کے شواہد"],
  mark_week_complete: ["Mark week complete", "ہفتہ مکمل نشان لگائیں"],
  submit_evidence: ["Submit evidence", "شواہد جمع کریں"],
  video_lesson: ["Video lesson", "ویڈیو سبق"],
  no_video_week: ["No video has been linked for this week yet.", "اس ہفتے کے لیے ابھی کوئی ویڈیو شامل نہیں کی گئی۔"],
  week_materials: ["Training materials", "تربیتی مواد"],
  no_materials_week: ["No materials for this week yet.", "اس ہفتے کے لیے ابھی کوئی مواد نہیں۔"],
  lesson_not_found: ["Lesson not found.", "سبق نہیں ملا۔"],
  // library
  k_kb: ["Knowledge base", "علمی ذخیرہ"],
  library_title: ["Library", "لائبریری"],
  lib_stats: ["{v} video lessons · {m} training materials · {l} official references",
    "{v} ویڈیو اسباق · {m} تربیتی مواد · {l} سرکاری حوالے"],
  search_library: ["Search videos, materials and links", "ویڈیوز، مواد اور لنکس تلاش کریں"],
  all_types: ["All types", "تمام اقسام"],
  videos: ["Videos", "ویڈیوز"],
  materials: ["Materials", "مواد"],
  links: ["Links", "لنکس"],
  all_modules: ["All modules", "تمام ماڈیولز"],
  general: ["General", "عمومی"],
  type_video: ["Video", "ویڈیو"],
  type_material: ["Material", "مواد"],
  type_reference: ["Reference", "حوالہ"],
  read_notes: ["Read notes", "نوٹس پڑھیں"],
  watch_video: ["Watch video ↗", "ویڈیو دیکھیں ↗"],
  open_link: ["Open ↗", "کھولیں ↗"],
  official_ref: ["Official reference ↗", "سرکاری حوالہ ↗"],
  nothing_library: ["Nothing in the library yet.", "لائبریری میں ابھی کچھ نہیں۔"],
  module_wide: ["Module-wide", "پورے ماڈیول کے لیے"],
  open_video: ["Open video ↗", "ویڈیو کھولیں ↗"],
  // projects
  k_portfolio: ["Portfolio", "پورٹ فولیو"],
  projects_title: ["Projects", "پروجیکٹس"],
  projects_sub: ["Seven portfolio projects. Each one becomes evidence you can show an employer.",
    "سات پورٹ فولیو پروجیکٹس۔ ہر ایک آپ کے لیے آجر کو دکھانے والا ثبوت بنتا ہے۔"],
  portfolio_piece: ["Portfolio piece · Week {n}", "پورٹ فولیو پیس · ہفتہ {n}"],
  deliverables: ["Deliverables", "قابلِ ترسیل اشیاء"],
  view_week: ["View week {n}", "ہفتہ {n} دیکھیں"],
  // quizzes
  k_assessment: ["Assessment", "جائزہ"],
  quizzes_title: ["Module quizzes", "ماڈیول کوئزز"],
  quizzes_sub: ["Five questions per module · pass mark 60% · unlimited retakes · your best score is kept",
    "ہر ماڈیول میں پانچ سوال · پاس مارک 60% · لامحدود دوبارہ کوشش · بہترین اسکور محفوظ"],
  attempted: ["Attempted", "کوشش کی گئی"],
  passed: ["Passed", "پاس"],
  module_of: ["Module {i} of {n}", "ماڈیول {i} از {n}"],
  not_attempted: ["not attempted", "کوشش نہیں کی"],
  best_attempts: ["best {p}% · {a} attempt(s)", "بہترین {p}% · {a} کوشش"],
  answered_of: ["{a} of {t} answered", "{t} میں سے {a} کا جواب دیا"],
  submit_answers: ["Submit answers", "جوابات جمع کریں"],
  module_passed: ["Module passed", "ماڈیول پاس"],
  not_passed: ["Not yet passed", "ابھی پاس نہیں ہوا"],
  correct_of: ["{s} of {t} correct", "{t} میں سے {s} درست"],
  best_so_far: ["Best so far: {p}% · Attempts: {a}", "اب تک بہترین: {p}% · کوششیں: {a}"],
  pass_note: [" · pass mark is 60%", " · پاس مارک 60% ہے"],
  correct: ["CORRECT", "درست"],
  incorrect: ["INCORRECT", "غلط"],
  your_answer: ["Your answer", "آپ کا جواب"],
  correct_answer: ["Correct", "درست جواب"],
  // assignments
  k_evidence: ["Evidence", "شواہد"],
  assignments_title: ["Assignments & evidence", "اسائنمنٹس اور شواہد"],
  assignments_sub: ["Submit weekly evidence. Files up to 8 MB: PDF, images, zip, Office, txt/md, log, pcap, py, sh.",
    "ہفتہ وار شواہد جمع کریں۔ 8 MB تک فائلیں: PDF، تصاویر، zip، Office، txt/md، log، pcap، py، sh۔"],
  week: ["Week", "ہفتہ"],
  title: ["Title", "عنوان"],
  written_answer: ["Written answer", "تحریری جواب"],
  file_optional: ["File (optional)", "فائل (اختیاری)"],
  your_submissions: ["Your submissions", "آپ کی جمع کردہ اشیاء"],
  no_submissions: ["No submissions yet.", "ابھی کوئی جمع نہیں ہوئی۔"],
  status: ["Status", "حیثیت"],
  grade: ["Grade", "گریڈ"],
  feedback: ["Feedback", "رائے"],
  file: ["File", "فائل"],
  submitted: ["Submitted", "جمع ہو گیا"],
  // timetable
  k_schedule: ["Schedule", "شیڈول"],
  timetable_title: ["Timetable & attendance", "ٹائم ٹیبل اور حاضری"],
  sessions: ["Sessions", "سیشنز"],
  session: ["Session", "سیشن"],
  date: ["Date", "تاریخ"],
  time: ["Time", "وقت"],
  location: ["Location", "مقام"],
  your_mark: ["Your mark", "آپ کی حاضری"],
  no_sessions: ["No sessions scheduled yet.", "ابھی کوئی سیشن طے نہیں۔"],
  // certificate
  k_credential: ["Credential", "سند"],
  certificate_title: ["Certificate", "سرٹیفکیٹ"],
  your_certificate: ["Your certificate", "آپ کا سرٹیفکیٹ"],
  cert_intro: ["Complete everything below to unlock your certificate.", "سرٹیفکیٹ حاصل کرنے کے لیے نیچے دی گئی تمام شرائط پوری کریں۔"],
  certifies: ["This certifies that", "یہ تصدیق کرتا ہے کہ"],
  completed_programme: ["has completed the 26-week programme", "نے 26 ہفتوں کا پروگرام مکمل کر لیا ہے"],
  issued: ["Issued {d} · Certificate No. {c}", "جاری کردہ {d} · سرٹیفکیٹ نمبر {c}"],
  eligibility: ["Eligibility", "اہلیت"],
  claim: ["Claim certificate", "سرٹیفکیٹ حاصل کریں"],
  cert_brand: ["VigilCore Academy · Professional Cyber Security Programme", "وِجل کور اکیڈمی · پروفیشنل سائبر سیکیورٹی پروگرام"],
  cert_title: ["Certificate of Completion", "تکمیل کا سرٹیفکیٹ"],
  // assessment
  k_grading: ["Grading", "گریڈنگ"],
  assessment_title: ["Assessment calculator", "جائزہ کیلکولیٹر"],
  assessment_sub: ["Enter your percentage score for each component to estimate your overall grade.",
    "اپنا مجموعی گریڈ معلوم کرنے کے لیے ہر جزو کا فیصد اسکور درج کریں۔"],
  weighted_grade: ["Weighted grade", "وزن شدہ گریڈ"],
  total: ["Total", "کل"],
  completion_check: ["Completion checklist", "تکمیل کی چیک لسٹ"],
  completion_note: ["Completion also needs an overall score of 60% or more, and every weekly evidence item submitted.",
    "تکمیل کے لیے مجموعی اسکور 60% یا اس سے زیادہ اور ہر ہفتہ وار شواہد جمع ہونا بھی ضروری ہے۔"],
  lessons_done: ["{n}/26 weekly lessons completed", "{n}/26 ہفتہ وار اسباق مکمل"],
  modules_done: ["{n}/6 modules completed", "{n}/6 ماڈیولز مکمل"],
  cisco_done: ["{n}/{t} Cisco badges marked complete", "{n}/{t} Cisco بیجز مکمل"],
  isc2_marked: ["ISC2 CC readiness marked", "ISC2 CC کی تیاری نشان زد"],
  attend_check: ["Attendance {p}% (80% needed)", "حاضری {p}% (80% درکار)"],
  band_Distinction: ["Distinction", "امتیاز"], band_Merit: ["Merit", "میرٹ"],
  band_Pass: ["Pass", "پاس"], band_Refer: ["Refer", "دوبارہ"],
  // roadmap / tools / certs / careers
  k_path: ["Path", "راستہ"],
  roadmap_title: ["Roadmap", "روڈ میپ"],
  roadmap_sub: ["Three phases, two gates.", "تین فیز، دو گیٹس۔"],
  gates: ["Gates", "گیٹس"],
  gate_week: ["Week {n}:", "ہفتہ {n}:"],
  assessment_weights: ["Assessment weights", "جائزے کے وزن"],
  k_arsenal: ["Lab arsenal", "لیب ٹولز"],
  tools_title: ["Tools", "ٹولز"],
  tools_sub: ["Every tool used in the programme, by module.", "پروگرام میں استعمال ہونے والے تمام ٹولز، ماڈیول کے لحاظ سے۔"],
  k_credentials: ["Credentials", "اسناد"],
  certs_title: ["Certifications", "سرٹیفیکیشنز"],
  certs_sub: ["Five Cisco badges and ISC2 CC readiness. Mark each one when you earn it.",
    "پانچ Cisco بیجز اور ISC2 CC کی تیاری۔ ہر ایک حاصل ہونے پر نشان لگائیں۔"],
  mark_earned: ["Mark earned", "حاصل ہو گیا"],
  undo: ["Undo", "واپس"],
  k_career: ["Career", "کیریئر"],
  careers_title: ["Careers", "کیریئر"],
  careers_sub: ["Five entry-level roles, with the portfolio evidence that gets you interviews.",
    "پانچ ابتدائی سطح کے کردار، اور وہ پورٹ فولیو شواہد جو آپ کو انٹرویو تک لے جائیں۔"],
  portfolio_evidence: ["Portfolio evidence", "پورٹ فولیو شواہد"],
  // settings
  k_security: ["Security", "سیکیورٹی"],
  account_title: ["Account", "اکاؤنٹ"],
  change_password: ["Change password", "پاس ورڈ بدلیں"],
  current_password: ["Current password", "موجودہ پاس ورڈ"],
  new_password: ["New password (8+ characters)", "نیا پاس ورڈ (کم از کم 8 حروف)"],
  update_password: ["Update password", "پاس ورڈ اپ ڈیٹ کریں"],
  password_changed: ["Password changed", "پاس ورڈ بدل گیا"],
  // tracks
  k_paths: ["Learning paths", "سیکھنے کے راستے"],
  tracks_title: ["Career tracks", "کیریئر ٹریکس"],
  tracks_sub: ["Beginner to advanced, for the roles this academy prepares you for. Start with IT and Networking, then pick a role.",
    "بنیادی سے جدید تک، ان کرداروں کے لیے جن کے لیے یہ اکیڈمی آپ کو تیار کرتی ہے۔ IT اور نیٹ ورکنگ سے شروع کریں، پھر کردار چنیں۔"],
  courses_done: ["{d} of {t} courses complete", "{t} میں سے {d} کورسز مکمل"],
  courses_count: ["{n} courses", "{n} کورسز"],
  hands_on: ["Hands-on:", "عملی کام:"],
  mark_course: ["Mark course complete", "کورس مکمل نشان لگائیں"],
  level_beginner: ["BEGINNER", "ابتدائی"],
  level_intermediate: ["INTERMEDIATE", "درمیانی"],
  level_advanced: ["ADVANCED", "جدید"],
  lvl_beginner: ["beginner", "ابتدائی"],
  lvl_intermediate: ["intermediate", "درمیانی"],
  lvl_advanced: ["advanced", "جدید"],
  // admin
  k_admin: ["Administration", "انتظامیہ"],
  admin_title: ["Admin Panel", "ایڈمن پینل"],
  st_users: ["users", "صارفین"],
  st_students: ["students", "طلبہ"],
  st_admins: ["admins", "ایڈمنز"],
  st_avg: ["average progress", "اوسط پیش رفت"],
  users: ["Users", "صارفین"],
  col_name: ["Name", "نام"],
  col_user: ["Username", "صارف نام"],
  col_role: ["Role", "کردار"],
  col_progress: ["Progress", "پیش رفت"],
  col_quizzes: ["Quizzes", "کوئزز"],
  col_attendance: ["Attendance", "حاضری"],
  col_passed: ["Passed", "پاس"],
  col_cert: ["Certificate", "سرٹیفکیٹ"],
  col_actions: ["Actions", "اعمال"],
  issue_cert: ["Issue certificate", "سرٹیفکیٹ جاری کریں"],
  reset_pw: ["Reset password", "پاس ورڈ ری سیٹ"],
  create_user: ["Create user", "صارف بنائیں"],
  role_student: ["Student", "طالب علم"],
  role_admin: ["Admin", "ایڈمن"],
  pw_8: ["Password (8+ characters)", "پاس ورڈ (کم از کم 8 حروف)"],
  library_admin: ["Library: videos, materials and links", "لائبریری: ویڈیوز، مواد اور لنکس"],
  library_admin_sub: ["Paste the link of a specific video (watch, youtu.be or shorts). Search pages are not accepted. Leave the week blank for module-wide material.",
    "کسی مخصوص ویڈیو کا لنک درج کریں (watch، youtu.be یا shorts)۔ سرچ صفحات قبول نہیں۔ ہفتہ خالی چھوڑیں تو مواد پورے ماڈیول کے لیے ہوگا۔"],
  type_label: ["Type", "قسم"],
  module_label: ["Module", "ماڈیول"],
  none: ["None", "کوئی نہیں"],
  link_label: ["Link (https://...)", "لنک (https://...)"],
  notes_label: ["Notes (for materials)", "نوٹس (مواد کے لیے)"],
  add_library: ["Add to library", "لائبریری میں شامل کریں"],
  video_specific: ["Video (link to a specific video)", "ویڈیو (مخصوص ویڈیو کا لنک)"],
  timetable_admin: ["Timetable", "ٹائم ٹیبل"],
  gen_26: ["Generate all 26 weeks", "تمام 26 ہفتے بنائیں"],
  gen_hint: ["Fails if sessions already exist.", "اگر سیشنز پہلے سے موجود ہوں تو ناکام ہوگا۔"],
  week1_date: ["Week 1 date", "ہفتہ 1 کی تاریخ"],
  start: ["Start", "شروع"],
  end: ["End", "اختتام"],
  add_single: ["Add a single session", "ایک سیشن شامل کریں"],
  add_session: ["Add session", "سیشن شامل کریں"],
  generate: ["Generate sessions", "سیشنز بنائیں"],
  attendance_btn: ["Attendance", "حاضری"],
  announcements: ["Announcements", "اعلانات"],
  ann_title: ["Title", "عنوان"],
  ann_msg: ["Message", "پیغام"],
  publish: ["Publish", "شائع کریں"],
  no_announcements: ["No announcements.", "کوئی اعلان نہیں۔"],
  review_queue: ["Assignment review queue", "اسائنمنٹ جائزہ قطار"],
  review_sub: ["Unreviewed submissions appear first.", "بغیر جائزے والی جمع شدہ اشیاء پہلے دکھائی جاتی ہیں۔"],
  status_passed: ["Passed", "پاس"],
  status_needs: ["Needs work", "بہتری درکار"],
  grade_0_100: ["Grade (0-100)", "گریڈ (0-100)"],
  feedback_label: ["Feedback", "رائے"],
  save_review: ["Save review", "جائزہ محفوظ کریں"],
  no_assignments: ["No assignments yet.", "ابھی کوئی اسائنمنٹ نہیں۔"],
  mark_all: ["Mark all present", "سب کو حاضر نشان زد کریں"],
  save_attendance: ["Save attendance", "حاضری محفوظ کریں"],
  no_students: ["No students yet.", "ابھی کوئی طالب علم نہیں۔"],
  roster: ["Attendance: W{n} · {d}", "حاضری: ہفتہ {n} · {d}"],
  set_status: ["Not recorded", "درج نہیں"],
  present: ["Present", "حاضر"],
  late: ["Late", "دیر سے"],
  absent: ["Absent", "غیر حاضر"],
  // dialogs & toasts
  reset_prompt: ["New password for this user (at least 8 characters):", "اس صارف کا نیا پاس ورڈ (کم از کم 8 حروف):"],
  reset_done: ["Password reset. The user has been logged out everywhere.", "پاس ورڈ ری سیٹ ہو گیا۔ صارف کو ہر جگہ سے لاگ آؤٹ کر دیا گیا۔"],
  confirm_delete_user: ["Delete {name} and all their data? This cannot be undone.", "{name} اور ان کا تمام ڈیٹا حذف کریں؟ یہ واپس نہیں ہو سکتا۔"],
  user_deleted: ["User deleted", "صارف حذف ہو گیا"],
  confirm_session: ["Delete this session and its attendance records?", "یہ سیشن اور اس کا حاضری ریکارڈ حذف کریں؟"],
  all_present: ["Everyone marked present", "سب کو حاضر نشان زد کر دیا گیا"],
  confirm_ann: ["Delete this announcement?", "یہ اعلان حذف کریں؟"],
  confirm_lib: ["Remove this item from the library?", "یہ آئٹم لائبریری سے ہٹائیں؟"],
  lib_removed: ["Removed from the library", "لائبریری سے ہٹا دیا گیا"],
  lib_added: ["Added to the library", "لائبریری میں شامل کر دیا گیا"],
  cert_issued: ["Certificate issued: {c}", "سرٹیفکیٹ جاری ہوا: {c}"],
  cert_issued_admin: ["Certificate issued", "سرٹیفکیٹ جاری ہوا"],
  file_too_big: ["That file is larger than 8 MB", "یہ فائل 8 MB سے بڑی ہے"],
  user_created: ["User created", "صارف بن گیا"],
  ann_published: ["Announcement published", "اعلان شائع ہو گیا"],
  sessions_generated: ["26 sessions generated", "26 سیشنز بن گئے"],
  session_added: ["Session added", "سیشن شامل ہو گیا"],
  review_saved: ["Review saved", "جائزہ محفوظ ہو گیا"],
  attendance_saved: ["Attendance saved", "حاضری محفوظ ہو گئی"],
  // tracks & course progress
  checklist_ok: ["✔", "✔"],
};

const t = (key, vars) => {
  const entry = T[key];
  if (!entry) return key;
  let s = entry[LANG === "ur" ? 1 : 0];
  if (vars) for (const k of Object.keys(vars)) s = s.split(`{${k}}`).join(String(vars[k]));
  return s;
};
// Content field in the current language, falling back to English.
const ct = (obj, field) => (LANG === "ur" && obj[`${field}_ur`]) ? obj[`${field}_ur`] : obj[field];

function applyLang() {
  document.documentElement.lang = LANG;
  document.documentElement.dir = LANG === "ur" ? "rtl" : "ltr";
  document.title = LANG === "ur" ? "وِجل کور اکیڈمی · سائبر سیکیورٹی" : "VigilCore Academy · Cyber Security Programme";
}
applyLang();

const langSwitch = () => `
  <div class="lang" role="group" aria-label="Language / زبان">
    <button type="button" class="${LANG === "en" ? "on" : ""}" data-action="lang" data-l="en" title="English">English</button>
    <button type="button" class="${LANG === "ur" ? "on" : ""}" data-action="lang" data-l="ur" title="اردو">اردو</button>
  </div>`;

const footer = () => `<footer class="foot">${t("footer")}</footer>`;

/* ----------------------------------------------------------- helpers */

const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

const chip = (text, cls = "info") => `<span class="chip ${cls}">${esc(text)}</span>`;
const STATUS_CLASS = { present: "ok", passed: "ok", late: "warn", absent: "bad", needs_work: "bad", submitted: "info" };
const statusLabel = { present: t("present"), late: t("late"), absent: t("absent"),
  passed: t("status_passed"), needs_work: t("status_needs"), submitted: t("submitted") };
const statusChip = (s) => chip(statusLabel[s] || s, STATUS_CLASS[s] || "info");
const stat = (value, label) => `<div class="stat"><b>${esc(value)}</b><span>${esc(label)}</span></div>`;
const progressBar = (p) => `<div class="progress" role="progressbar" aria-valuenow="${p}" aria-valuemin="0" aria-valuemax="100"><div style="width:${p}%"></div></div>`;
const v = (form, name) => form.elements[name].value.trim();
const val = (id) => (document.getElementById(id)?.value || "").toLowerCase();
const LETTERS = ["A", "B", "C", "D", "E", "F"];
const LEVELS = ["beginner", "intermediate", "advanced"];

const LOGO_SVG = `<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false">
  <path d="M32 3.5 55 12.2v18.6c0 15.2-10.3 26.6-23 29.7C19.3 57.4 9 46 9 30.8V12.2L32 3.5Z"
    fill="#0b0d14" stroke="#ef4444" stroke-width="3" stroke-linejoin="round"/>
  <path d="M32 16.5 44.2 37.6H19.8Z" fill="none" stroke="#3b82f6" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="32" cy="16.5" r="3.8" fill="#ef4444"/>
  <circle cx="44.2" cy="37.6" r="3.8" fill="#3b82f6"/>
  <circle cx="19.8" cy="37.6" r="3.8" fill="#3b82f6"/></svg>`;
const brandHtml = () => `<div class="brand">${LOGO_SVG}<span class="wordmark">VigilCore<small>${t("brand_sub")}</small></span></div>`;

async function api(method, path, body) {
  const opts = { method, credentials: "same-origin", headers: {} };
  if (body !== undefined) {
    opts.headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }
  const res = await fetch(path, opts);
  let data = {};
  try { data = await res.json(); } catch (_) { /* empty body */ }
  if (!res.ok) {
    const err = new Error(data.error || `Request failed (${res.status})`);
    err.status = res.status;
    throw err;
  }
  return data;
}

function toast(message, ok = true) {
  const el = document.createElement("div");
  el.className = `toast ${ok ? "ok" : "bad"}`;
  el.textContent = message;
  document.body.appendChild(el);
  setTimeout(() => el.remove(), 3500);
}

async function loadContent() {
  if (!S.content) S.content = await api("GET", "/api/content");
  return S.content;
}

function readBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result).split(",")[1]);
    reader.onerror = () => reject(new Error("Could not read the file"));
    reader.readAsDataURL(file);
  });
}

/* ------------------------------------------------ videos & materials */

// Extracts only an 11-character YouTube id, so the embed URL is always safe.
const ytId = (url) => {
  const m = String(url || "").match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/)|youtu\.be\/)([A-Za-z0-9_-]{11})/);
  return m ? m[1] : null;
};
const safeUrl = (u) => (/^https?:\/\//.test(u || "") ? esc(u) : "#");

function videoBlock(r) {
  const id = ytId(r.url);
  return `
    <div class="video-card">
      ${id ? `<div class="embed"><iframe src="https://www.youtube-nocookie.com/embed/${id}"
        title="${esc(r.title)}" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"
        allowfullscreen></iframe></div>` : ""}
      <div class="video-meta"><b>${esc(r.title)}</b>
        <a class="btn small blue" href="${safeUrl(r.url)}" target="_blank" rel="noopener noreferrer">${t("open_video")}</a></div>
    </div>`;
}

function materialBlock(r) {
  return `<article class="material"><h3>${esc(ct(r, "title"))}</h3>
    ${r.body ? `<pre class="notes">${esc(r.body)}</pre>` : ""}
    ${r.url ? `<a href="${safeUrl(r.url)}" target="_blank" rel="noopener noreferrer">${t("official_ref")}</a>` : ""}
  </article>`;
}

function linkList(links) {
  return `<ul class="linklist">${links.map((r) =>
    `<li><a href="${safeUrl(r.url)}" target="_blank" rel="noopener noreferrer">${esc(ct(r, "title"))} ↗</a></li>`).join("")}</ul>`;
}

function weekResources(list, week, slug) {
  const mine = (r) => r.week === week || (!r.week && r.module_slug === slug);
  const vids = list.filter((r) => r.kind === "video" && r.week === week);
  const mats = list.filter((r) => r.kind === "material" && mine(r));
  const links = list.filter((r) => r.kind === "link" && mine(r));
  return `
    <section class="card"><h2>${t("video_lesson")}</h2>
      ${vids.map(videoBlock).join("") || `<p class="muted">${t("no_video_week")}</p>`}
    </section>
    <section class="card"><h2>${t("week_materials")}</h2>
      ${mats.map(materialBlock).join("") || `<p class="muted">${t("no_materials_week")}</p>`}
      ${links.length ? `<h4>${t("reference_links")}</h4>${linkList(links)}` : ""}
    </section>`;
}

function moduleResources(list, slug) {
  const mats = list.filter((r) => r.kind === "material" && !r.week && r.module_slug === slug);
  const links = list.filter((r) => r.kind === "link" && r.module_slug === slug);
  return `${mats.map(materialBlock).join("")}${links.length ? `<h4>${t("reference_links")}</h4>${linkList(links)}` : ""}`;
}

/* ------------------------------------------------------------- pages */

const attendanceCard = (a) => `
  <section class="card ${a.below_required ? "bad" : "ok"}">
    <h2>${t("attendance")}</h2>
    <p><b style="font-size:1.5rem">${a.percent}%</b>
      <span class="muted">${t("attended_of", { a: a.attended, h: a.held, r: a.required })}</span></p>
    ${progressBar(a.percent)}
    ${a.below_required ? `<p class="bad-t" style="margin-top:.6rem">${t("attendance_warn", { r: a.required })}</p>` : ""}
  </section>`;

const sessionLine = (s) => `<b>W${s.week} · ${esc(s.title)}</b><br>
  <small>${esc(s.date)} · ${esc(s.start_time)}–${esc(s.end_time)} · ${esc(s.location)}</small>`;

async function dashboard(_, me) {
  const [p, ann, ses] = await Promise.all([
    api("GET", "/api/progress"), api("GET", "/api/announcements"), api("GET", "/api/sessions")]);
  const upcoming = ses.sessions.find((s) => !s.is_past);
  return `
    <header class="pagehead"><span class="kicker">${t("k_command")}</span>
      <h1>${t("welcome", { name: esc(me.name) })}</h1>
      <p class="muted">${t("dash_sub")}</p></header>
    <div class="grid4">${stat("26", t("st_weeks"))}${stat("6", t("st_modules"))}${stat("5+1", t("st_certs"))}${stat(`${ses.attendance.percent}%`, t("st_attendance"))}</div>
    <section class="card"><h2>${t("your_progress", { p: p.percent })}</h2>${progressBar(p.percent)}
      <p class="muted">${t("progress_detail", { l: p.lessons_done, m: p.modules_done, c: p.certs_done })}</p></section>
    ${ses.attendance.below_required ? attendanceCard(ses.attendance) : ""}
    <div class="grid2">
      <section class="card"><h2>${t("next_session")}</h2>${upcoming ? sessionLine(upcoming) : `<p class="muted">${t("no_upcoming")}</p>`}</section>
      <section class="card"><h2>${t("notice_board")}</h2>
        ${ann.announcements.length ? ann.announcements.map((a) =>
          `<div style="margin-bottom:.8rem"><b>${esc(a.title)}</b><br><span>${esc(a.body)}</span><br><small class="muted">${esc(a.created_at)}</small></div>`).join("")
          : `<p class="muted">${t("nothing_posted")}</p>`}
      </section>
    </div>`;
}

async function tracks(arg) {
  const [c, p] = await Promise.all([loadContent(), api("GET", "/api/progress")]);
  const active = c.tracks.find((x) => x.key === arg) || c.tracks[0];
  const courses = c.courses.filter((x) => x.track === active.key);
  const doneCount = courses.filter((x) => p.items[x.key]).length;
  const pct = courses.length ? Math.round(doneCount / courses.length * 100) : 0;
  return `
    <header class="pagehead"><span class="kicker">${t("k_paths")}</span><h1>${t("tracks_title")}</h1>
      <p class="muted">${t("tracks_sub")}</p></header>
    <nav class="track-tabs">${c.tracks.map((x) => `<a href="#/tracks/${x.key}" class="${x.key === active.key ? "on" : ""}">${esc(ct(x, "title"))}</a>`).join("")}</nav>
    <section class="card track-hero">
      <div><span class="kicker">${esc(ct(active, "audience"))}</span><h2>${esc(ct(active, "title"))}</h2><p>${esc(ct(active, "summary"))}</p></div>
      <div class="track-meter"><b>${pct}%</b><small>${t("courses_done", { d: doneCount, t: courses.length })}</small>${progressBar(pct)}</div>
    </section>
    ${LEVELS.map((lvl) => {
      const list = courses.filter((x) => x.level === lvl);
      if (!list.length) return "";
      return `
        <h3 class="level-head level-${lvl}">${t(`level_${lvl}`)} <small class="muted">${t("courses_count", { n: list.length })}</small></h3>
        <div class="grid2">${list.map((x) => {
          const done = !!p.items[x.key];
          return `
          <article class="card course ${done ? "done" : ""}">
            <div class="row" style="justify-content:space-between"><span class="chip level-${lvl}">${t(`lvl_${lvl}`)}</span>${done ? chip(LANG === "ur" ? "مکمل" : "done", "ok") : ""}</div>
            <h3>${esc(ct(x, "title"))}</h3>
            <p>${esc(ct(x, "summary"))}</p>
            <ul>${x.topics.map((tp) => `<li>${esc(tp)}</li>`).join("")}</ul>
            ${LANG === "ur" ? `<p class="muted tiny">${t("topics_en_note")}</p>` : ""}
            <p class="hands"><b>${t("hands_on")}</b> ${esc(x.hands_on)}</p>
            <button class="btn small ${done ? "" : "blue"}" data-action="toggle" data-key="${x.key}" data-done="${done}">${done ? t("mark_incomplete") : t("mark_course")}</button>
          </article>`;
        }).join("")}</div>`;
    }).join("")}`;
}

async function modules() {
  const [c, p, res] = await Promise.all([loadContent(), api("GET", "/api/progress"), api("GET", "/api/resources")]);
  return `
    <header class="pagehead"><span class="kicker">${t("k_curriculum")}</span><h1>${t("modules_title")}</h1></header>
    <div class="toolbar">
      <input id="modSearch" type="search" placeholder="${t("search_outcomes")}">
      <select id="modPhase"><option value="">${t("all_phases")}</option><option value="1">${t("phase_n", { n: 1 })}</option>
        <option value="2">${t("phase_n", { n: 2 })}</option><option value="3">${t("phase_n", { n: 3 })}</option></select>
    </div>
    ${c.modules.map((m) => {
      const done = !!p.items[m.key];
      const text = [m.title, ...m.outcomes, ...m.tools].join(" ").toLowerCase();
      return `
      <details class="card mcard" data-phase="${m.phase}" data-text="${esc(text)}">
        <summary>${esc(ct(m, "title"))} ${chip(t("weeks_range", { a: m.week_start, b: m.week_end }))} ${done ? chip(t("complete"), "ok") : ""}</summary>
        <p>${esc(ct(m, "extended_content"))}</p>
        <h4>${t("outcomes")}</h4><ul>${m.outcomes.map((o) => `<li>${esc(o)}</li>`).join("")}</ul>
        <h4>${t("tools")}</h4><div class="tags">${m.tools.map((x) => `<span class="tag">${esc(x)}</span>`).join("")}</div>
        <h4>${t("training_materials")}</h4>${moduleResources(res.resources, m.slug) || `<p class="muted">${t("materials_soon")}</p>`}
        <p style="margin-top:1rem"><button class="btn small" data-action="toggle" data-key="${m.key}" data-done="${done}">${done ? t("mark_incomplete") : t("mark_complete")}</button></p>
      </details>`;
    }).join("")}`;
}

async function weeks() {
  const [c, p] = await Promise.all([loadContent(), api("GET", "/api/progress")]);
  return `
    <header class="pagehead"><span class="kicker">${t("k_syllabus")}</span><h1>${t("weekly_title")}</h1><p class="muted">${t("n_complete", { n: p.lessons_done })}</p></header>
    <div class="weekgrid">${c.lessons.map((l) => `
      <a class="weekcell ${p.items[l.key] ? "done" : ""}" href="#/week/${l.week}">
        <b>W${l.week}</b><span>${esc(ct(l, "title"))}</span></a>`).join("")}</div>`;
}

async function week(arg) {
  const n = Number(arg) || 1;
  const [c, p, res] = await Promise.all([loadContent(), api("GET", "/api/progress"), api("GET", "/api/resources")]);
  const l = c.lessons.find((x) => x.week === n);
  if (!l) return `<p class="muted">${t("lesson_not_found")}</p>`;
  const mod = c.modules.find((m) => m.key === l.module_key);
  const done = !!p.items[l.key];
  return `
    <header class="pagehead"><span class="kicker">${t("n_of_26", { n })} · ${esc(mod ? ct(mod, "title") : ct(l, "module_title"))}</span>
      <h1>${esc(ct(l, "title"))}</h1></header>
    <section class="card">
      <h2>${t("learning_topics")}</h2><ul>${l.topics.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
      ${LANG === "ur" ? `<p class="muted tiny">${t("topics_en_note")}</p>` : ""}
      <h2 style="margin-top:1.1rem">${t("hands_on_lab")}</h2><p>${esc(l.lab_task)}</p>
      <h2 style="margin-top:1.1rem">${t("evidence_submit")}</h2><p>${esc(l.evidence)}</p>
      <div class="row" style="margin-top:1rem">
        <button class="btn" data-action="toggle" data-key="${l.key}" data-done="${done}">${done ? t("mark_incomplete") : t("mark_week_complete")}</button>
        <a class="btn blue" href="#/assignments/${n}">${t("submit_evidence")}</a>
      </div>
    </section>
    ${weekResources(res.resources, n, mod && mod.slug)}
    <nav class="pager">
      ${n > 1 ? `<a href="#/week/${n - 1}">${t("prev_week", { n: n - 1 })}</a>` : "<span></span>"}
      ${n < 26 ? `<a href="#/week/${n + 1}">${t("next_week", { n: n + 1 })}</a>` : "<span></span>"}
    </nav>`;
}

async function library() {
  const [res, c] = await Promise.all([api("GET", "/api/resources"), loadContent()]);
  const count = (k) => res.resources.filter((r) => r.kind === k).length;
  return `
    <header class="pagehead"><span class="kicker">${t("k_kb")}</span><h1>${t("library_title")}</h1>
      <p class="muted">${t("lib_stats", { v: count("video"), m: count("material"), l: count("link") })}</p></header>
    <div class="toolbar">
      <input id="libSearch" type="search" placeholder="${t("search_library")}">
      <select id="libKind"><option value="">${t("all_types")}</option><option value="video">${t("videos")}</option>
        <option value="material">${t("materials")}</option><option value="link">${t("links")}</option></select>
      <select id="libModule"><option value="">${t("all_modules")}</option>
        ${c.modules.map((m) => `<option value="${esc(m.slug)}">${esc(ct(m, "title"))}</option>`).join("")}</select>
    </div>
    <div class="grid2">
      ${res.resources.map((r) => {
        const mod = c.modules.find((m) => m.slug === r.module_slug);
        const where = r.week ? `W${r.week}` : (mod ? ct(mod, "title") : t("general"));
        const kindLabel = { video: t("type_video"), material: t("type_material"), link: t("type_reference") }[r.kind];
        const text = `${r.title} ${ct(r, "title")} ${r.body} ${where}`.toLowerCase();
        return `
        <article class="card lib-item" data-kind="${r.kind}" data-module="${esc(r.module_slug || "")}" data-text="${esc(text)}">
          <div>${chip(kindLabel, r.kind === "video" ? "bad" : r.kind === "material" ? "ok" : "info")} <small class="muted">${esc(where)}</small></div>
          <h3 style="margin-top:.5rem">${esc(ct(r, "title"))}</h3>
          ${r.kind === "material" ? `<details><summary>${t("read_notes")}</summary><pre class="notes">${esc(r.body)}</pre></details>` : ""}
          ${r.url ? `<a href="${safeUrl(r.url)}" target="_blank" rel="noopener noreferrer">${r.kind === "video" ? t("watch_video") : t("open_link")}</a>` : ""}
        </article>`;
      }).join("") || `<p class="muted">${t("nothing_library")}</p>`}
    </div>`;
}

function filterLibrary() {
  const q = val("libSearch");
  const kind = document.getElementById("libKind")?.value || "";
  const mod = document.getElementById("libModule")?.value || "";
  document.querySelectorAll(".lib-item").forEach((el) => {
    el.hidden = !(el.dataset.text.includes(q) && (!kind || el.dataset.kind === kind) && (!mod || el.dataset.module === mod));
  });
}

async function projects() {
  const { projects: list } = await api("GET", "/api/projects");
  return `
    <header class="pagehead"><span class="kicker">${t("k_portfolio")}</span><h1>${t("projects_title")}</h1>
      <p class="muted">${t("projects_sub")}</p></header>
    <div class="project-grid">${list.map((pr) => `
      <article class="card project">
        <span class="kicker">${t("portfolio_piece", { n: pr.week })}</span>
        <h2>${esc(ct(pr, "title"))}</h2>
        <p>${esc(pr.brief)}</p>
        <h4>${t("deliverables")}</h4>
        <ul>${pr.deliverables.map((d) => `<li>${esc(d)}</li>`).join("")}</ul>
        <div class="tags" style="margin-top:.6rem">${pr.skills.map((s) => `<span class="tag">${esc(s)}</span>`).join("")}</div>
        <div class="row">
          <a class="btn" href="#/assignments/${pr.week}">${t("submit_evidence")}</a>
          <a href="#/week/${pr.week}">${t("view_week", { n: pr.week })}</a>
        </div>
      </article>`).join("")}</div>`;
}

async function quizzes() {
  const { quizzes: list } = await api("GET", "/api/quizzes");
  const passed = list.filter((q) => q.result && q.result.passed).length;
  const attempted = list.filter((q) => q.result).length;
  return `
    <header class="pagehead quiz-hero">
      <div><span class="kicker">${t("k_assessment")}</span><h1>${t("quizzes_title")}</h1>
        <p class="muted">${t("quizzes_sub")}</p>
        ${LANG === "ur" ? `<p class="muted">${t("quiz_lang_note")}</p>` : ""}</div>
      <div class="quiz-summary">
        <div class="quiz-pill">${t("attempted")}<b>${attempted}/${list.length}</b></div>
        <div class="quiz-pill">${t("passed")}<b>${passed}/${list.length}</b></div>
      </div>
    </header>
    ${list.map((q, qi) => `
      <section class="card quiz" id="quiz-${q.id}">
        <div class="quiz-head">
          <div><span class="kicker">${t("module_of", { i: qi + 1, n: list.length })}</span><h2>${esc(q.title)}</h2></div>
          ${q.result
            ? chip(t("best_attempts", { p: q.result.percent, a: q.result.attempts }), q.result.passed ? "ok" : "warn")
            : chip(t("not_attempted"), "info")}
        </div>
        <form data-form="quiz" data-quiz="${q.id}">
          <div class="quiz-progress">
            <div class="progress"><div class="qbar" style="width:0%"></div></div>
            <small class="qcount">${t("answered_of", { a: 0, t: q.questions.length })}</small>
          </div>
          ${q.questions.map((x, i) => `
            <fieldset class="qcard" data-qid="${x.id}">
              <legend><span class="qnum">${String(i + 1).padStart(2, "0")}</span>${esc(x.question)}</legend>
              <div class="options">
                ${x.options.map((o, j) => `
                  <label class="opt-card">
                    <input type="radio" name="q${x.id}" value="${j}">
                    <span class="letter">${LETTERS[j]}</span>
                    <span class="otext">${esc(o)}</span>
                  </label>`).join("")}
              </div>
            </fieldset>`).join("")}
          <div class="quiz-actions"><button class="btn" type="submit">${t("submit_answers")}</button></div>
        </form>
        <div class="result-panel" id="res-${q.id}" hidden></div>
      </section>`).join("")}`;
}

function renderQuizResult(quizId, r) {
  const box = document.getElementById(`res-${quizId}`);
  const color = r.passed ? "var(--green)" : "var(--red)";
  box.hidden = false;
  box.innerHTML = `
    <div class="result-head">
      <div class="ring" style="--p:${r.percent};--c:${color}"><span>${r.percent}%</span></div>
      <div>
        <span class="kicker">${r.passed ? t("module_passed") : t("not_passed")}</span>
        <h3 style="margin:.2rem 0">${t("correct_of", { s: r.score, t: r.total })}</h3>
        <p class="muted">${t("best_so_far", { p: r.best_percent, a: r.attempts })}${r.passed ? "" : t("pass_note")}</p>
      </div>
    </div>
    ${r.review.map((x, i) => `
      <div class="rev ${x.correct ? "ok" : "bad"}">
        <span class="${x.correct ? "tag-ok" : "tag-bad"}">${i + 1}. ${x.correct ? t("correct") : t("incorrect")}</span>
        <span>${esc(x.question)}</span>
        <span class="expl">${x.correct ? "" : `${t("your_answer")}: ${x.your_answer === null ? t("not_answered") : esc(LETTERS[x.your_answer] + ". " + x.options[x.your_answer])} · `}
          ${t("correct_answer")}: ${esc(LETTERS[x.correct_index] + ". " + x.options[x.correct_index])}</span>
        <span class="expl">${esc(x.explanation)}</span>
      </div>`).join("")}`;
  box.scrollIntoView({ behavior: "smooth", block: "start" });
}

function updateQuizProgress(form) {
  const cards = [...form.querySelectorAll("[data-qid]")];
  const answered = cards.filter((fs) => fs.querySelector("input:checked")).length;
  form.querySelector(".qbar").style.width = `${Math.round(answered / cards.length * 100)}%`;
  form.querySelector(".qcount").textContent = t("answered_of", { a: answered, t: cards.length });
}

async function assignments(arg) {
  const { assignments: list } = await api("GET", "/api/assignments");
  const preset = Number(arg) || 0;
  const weekOptions = Array.from({ length: 26 }, (_, i) =>
    `<option value="${i + 1}" ${preset === i + 1 ? "selected" : ""}>${t("week")} ${i + 1}</option>`).join("");
  return `
    <header class="pagehead"><span class="kicker">${t("k_evidence")}</span><h1>${t("assignments_title")}</h1>
      <p class="muted">${t("assignments_sub")}</p></header>
    <section class="card"><h2>${t("submit_evidence")}</h2>
      <form data-form="assignment" class="stack">
        <label>${t("week")} <select name="week">${weekOptions}</select></label>
        <label>${t("title")} <input name="title" required minlength="3" maxlength="120"></label>
        <label>${t("written_answer")} <textarea name="body" rows="5" maxlength="5000"></textarea></label>
        <label>${t("file_optional")} <input type="file" name="file"></label>
        <div><button class="btn" type="submit">${t("submit")}</button></div>
      </form></section>
    <section class="card"><h2>${t("your_submissions")}</h2>
      ${list.length ? `<div class="scroll"><table class="table"><thead><tr>
        <th>${t("week")}</th><th>${t("title")}</th><th>${t("status")}</th><th>${t("grade")}</th><th>${t("feedback")}</th><th>${t("file")}</th></tr></thead><tbody>
        ${list.map((a) => `<tr><td>W${a.week}</td><td>${esc(a.title)}</td><td>${statusChip(a.status)}</td>
          <td>${a.grade ?? "—"}</td><td>${esc(a.feedback) || "—"}</td>
          <td>${a.has_file ? `<a href="/api/assignments/${a.id}/file">${esc(a.filename)}</a>` : "—"}</td></tr>`).join("")}
        </tbody></table></div>` : `<p class="muted">${t("no_submissions")}</p>`}
    </section>`;
}

async function timetable() {
  const d = await api("GET", "/api/sessions");
  return `
    <header class="pagehead"><span class="kicker">${t("k_schedule")}</span><h1>${t("timetable_title")}</h1></header>
    ${attendanceCard(d.attendance)}
    <section class="card"><h2>${t("sessions")}</h2><div class="scroll"><table class="table">
      <thead><tr><th>${t("week")}</th><th>${t("session")}</th><th>${t("date")}</th><th>${t("time")}</th><th>${t("location")}</th><th>${t("your_mark")}</th></tr></thead>
      <tbody>${d.sessions.map((s) => `
        <tr class="${s.is_past ? "past" : ""}"><td>W${s.week}</td><td>${esc(s.title)}</td><td>${esc(s.date)}</td>
          <td>${esc(s.start_time)}–${esc(s.end_time)}</td><td>${esc(s.location)}</td>
          <td>${s.my_status ? statusChip(s.my_status) : `<span class="muted">${s.is_past ? t("not_recorded") : t("upcoming")}</span>`}</td></tr>`).join("")
        || `<tr><td colspan="6">${t("no_sessions")}</td></tr>`}
      </tbody></table></div></section>`;
}

async function certificate() {
  const d = await api("GET", "/api/certificate");
  if (d.certificate) {
    const issued = String(d.certificate.issued_at).slice(0, 10);
    return `
      <header class="pagehead no-print"><span class="kicker">${t("k_credential")}</span><h1>${t("your_certificate")}</h1></header>
      <div class="toolbar no-print"><button class="btn" data-action="print">${t("print_pdf")}</button></div>
      <article class="cert-sheet">
        <div class="cert-brand">${t("cert_brand")}</div>
        <h1>${t("cert_title")}</h1>
        <p>${t("certifies")}</p>
        <div class="name">${esc(d.certificate.name)}</div>
        <p>${t("completed_programme")}</p>
        <p>${t("issued", { d: issued, c: `<b>${esc(d.certificate.code)}</b>` })}</p>
      </article>`;
  }
  return `
    <header class="pagehead"><span class="kicker">${t("k_credential")}</span><h1>${t("certificate_title")}</h1><p class="muted">${t("cert_intro")}</p></header>
    <section class="card"><h2>${t("eligibility")}</h2>
      <ul class="checklist">${d.checklist.map((x) => `<li class="${x.done ? "ok" : "bad"}">${x.done ? "✔" : "✖"} ${esc(x.label)}</li>`).join("")}</ul>
      <button class="btn" data-action="claim" ${d.eligible ? "" : "disabled"}>${t("claim")}</button>
    </section>`;
}

async function assessment() {
  const [c, p, ses] = await Promise.all([loadContent(), api("GET", "/api/progress"), api("GET", "/api/sessions")]);
  const cisco = c.certifications.filter((x) => x.provider === "Cisco");
  const ciscoDone = cisco.filter((x) => p.items[x.key]).length;
  const checks = [
    [t("lessons_done", { n: p.lessons_done }), p.lessons_done >= 26],
    [t("modules_done", { n: p.modules_done }), p.modules_done >= 6],
    [t("cisco_done", { n: ciscoDone, t: cisco.length }), ciscoDone === cisco.length],
    [t("isc2_marked"), !!p.items.c3],
    [t("attend_check", { p: ses.attendance.percent }), !ses.attendance.below_required && ses.attendance.held > 0],
  ];
  return `
    <header class="pagehead"><span class="kicker">${t("k_grading")}</span><h1>${t("assessment_title")}</h1>
      <p class="muted">${t("assessment_sub")}</p></header>
    <section class="card"><h2>${t("weighted_grade")}</h2>
      <div class="stack">
        ${c.assessment.map((x) => `<label>${esc(ct(x, "label"))} (${x.weight}%)
          <input type="number" min="0" max="100" step="0.1" value="0" data-weight="${x.weight}" data-calc></label>`).join("")}
      </div>
      <div class="result-big" id="calcOut"></div>
    </section>
    <section class="card"><h2>${t("completion_check")}</h2>
      <ul class="checklist">${checks.map(([label, ok]) => `<li class="${ok ? "ok" : "bad"}">${ok ? "✔" : "✖"} ${esc(label)}</li>`).join("")}</ul>
      <p class="muted">${t("completion_note")}</p>
    </section>`;
}

function calcGrade() {
  const inputs = [...document.querySelectorAll("[data-calc]")];
  const total = inputs.reduce((sum, el) => sum + (Number(el.value) || 0) * Number(el.dataset.weight) / 100, 0);
  const bands = S.content.grade_bands;
  const band = bands.find((b) => total >= b.min) || bands[bands.length - 1];
  const out = document.getElementById("calcOut");
  if (out) out.innerHTML = `${t("total")}: ${total.toFixed(1)}% · ${chip(t(`band_${band.label}`), band.label === "Refer" ? "bad" : "ok")}`;
}

async function roadmap() {
  const c = await loadContent();
  return `
    <header class="pagehead"><span class="kicker">${t("k_path")}</span><h1>${t("roadmap_title")}</h1><p class="muted">${t("roadmap_sub")}</p></header>
    ${c.phases.map((ph) => `<section class="card"><h2>${esc(ct(ph, "title"))} <small class="muted">${esc(ph.weeks)}</small></h2>
      <p>${esc(ct(ph, "summary"))}</p></section>`).join("")}
    <section class="card"><h2>${t("gates")}</h2><ul>${c.gates.map((g) => `<li><b>${t("gate_week", { n: g.week })}</b> ${esc(ct(g, "text"))}</li>`).join("")}</ul></section>
    <section class="card"><h2>${t("assessment_weights")}</h2><ul>${c.assessment.map((a) => `<li>${esc(ct(a, "label"))}: ${a.weight}%</li>`).join("")}</ul></section>`;
}

async function tools() {
  const c = await loadContent();
  return `
    <header class="pagehead"><span class="kicker">${t("k_arsenal")}</span><h1>${t("tools_title")}</h1><p class="muted">${t("tools_sub")}</p></header>
    ${c.modules.map((m) => `<section class="card"><h2>${esc(ct(m, "title"))}</h2>
      <div class="tags">${m.tools.map((x) => `<span class="tag">${esc(x)}</span>`).join("")}</div></section>`).join("")}`;
}

async function certs() {
  const [c, p] = await Promise.all([loadContent(), api("GET", "/api/progress")]);
  return `
    <header class="pagehead"><span class="kicker">${t("k_credentials")}</span><h1>${t("certs_title")}</h1>
      <p class="muted">${t("certs_sub")}</p></header>
    <section class="card"><ul class="checklist">
      ${c.certifications.map((x) => `<li class="${p.items[x.key] ? "ok" : ""}">
        <button class="btn small" data-action="toggle" data-key="${x.key}" data-done="${!!p.items[x.key]}">${p.items[x.key] ? t("undo") : t("mark_earned")}</button>
        ${esc(x.provider)}: ${esc(x.name)} <small class="muted">(W${x.week})</small></li>`).join("")}
    </ul></section>`;
}

async function careers() {
  const c = await loadContent();
  return `
    <header class="pagehead"><span class="kicker">${t("k_career")}</span><h1>${t("careers_title")}</h1>
      <p class="muted">${t("careers_sub")}</p></header>
    <div class="grid2">${c.careers.map((r) => `<section class="card"><h2>${esc(ct(r, "title"))}</h2><p>${esc(ct(r, "summary"))}</p>
      <h4>${t("portfolio_evidence")}</h4><ul>${r.portfolio.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></section>`).join("")}</div>`;
}

async function settings() {
  return `
    <header class="pagehead"><span class="kicker">${t("k_security")}</span><h1>${t("account_title")}</h1></header>
    <section class="card narrow"><h2>${t("change_password")}</h2>
      <form data-form="change-password" class="stack">
        <label>${t("current_password")} <input type="password" name="current" required autocomplete="current-password"></label>
        <label>${t("new_password")} <input type="password" name="new" required minlength="8" autocomplete="new-password"></label>
        <div><button class="btn" type="submit">${t("update_password")}</button></div>
      </form></section>`;
}

const userRow = (x, meId) => `
  <tr><td>${esc(x.name)}</td><td>${esc(x.username)}</td><td>${chip(x.role === "admin" ? t("role_admin") : t("role_student"), x.role === "admin" ? "info" : "")}</td>
    <td>${x.progress_percent}%</td>
    <td>${x.quizzes_attempted}/6 · ${LANG === "ur" ? "اوسط" : "avg"} ${x.quiz_average}%</td>
    <td class="${x.attendance_low ? "bad-t" : ""}">${x.attendance_percent}%${x.attendance_low ? " ⚠" : ""}</td>
    <td>${x.assignments_passed}</td>
    <td>${x.certificate_code ? esc(x.certificate_code) : "—"}</td>
    <td class="actions">
      ${x.certificate_code ? "" : `<button class="btn small" data-action="issue-cert" data-id="${x.id}">${t("issue_cert")}</button>`}
      <button class="btn small blue" data-action="reset-user" data-id="${x.id}">${t("reset_pw")}</button>
      ${x.id === meId ? "" : `<button class="btn small danger" data-action="delete-user" data-id="${x.id}" data-name="${esc(x.username)}">${t("delete")}</button>`}
    </td></tr>`;

const reviewCard = (a) => `
  <div class="card review">
    <div><b>${esc(a.student_name)}</b> (${esc(a.username)}) · ${t("week")} ${a.week} · ${esc(a.title)} ${statusChip(a.status)}</div>
    ${a.body ? `<p>${esc(a.body)}</p>` : ""}
    ${a.has_file ? `<p><a href="/api/assignments/${a.id}/file">${t("download")} ${esc(a.filename)}</a></p>` : ""}
    <form data-form="grade" data-id="${a.id}" class="stack">
      <div class="inline">
        <label>${t("status")} <select name="status"><option value="passed" ${a.status === "passed" ? "selected" : ""}>${t("status_passed")}</option>
          <option value="needs_work" ${a.status === "needs_work" ? "selected" : ""}>${t("status_needs")}</option></select></label>
        <label>${t("grade_0_100")} <input name="grade" type="number" min="0" max="100" value="${a.grade ?? ""}"></label>
      </div>
      <label>${t("feedback_label")} <textarea name="feedback" rows="2" maxlength="2000">${esc(a.feedback)}</textarea></label>
      <div><button class="btn small" type="submit">${t("save_review")}</button></div>
    </form>
  </div>`;

async function admin(_, me) {
  const [u, a, ann, ses, res, c] = await Promise.all([
    api("GET", "/api/admin/users"), api("GET", "/api/admin/assignments"),
    api("GET", "/api/announcements"), api("GET", "/api/sessions"),
    api("GET", "/api/resources"), loadContent()]);
  const s = u.stats;
  const modOptions = c.modules.map((m) => `<option value="${esc(m.slug)}">${esc(ct(m, "title"))}</option>`).join("");
  const weekOptions = Array.from({ length: 26 }, (_, i) => `<option value="${i + 1}">W${i + 1}</option>`).join("");
  return `
    <header class="pagehead"><span class="kicker">${t("k_admin")}</span><h1>${t("admin_title")}</h1></header>
    <div class="grid4">${stat(s.users, t("st_users"))}${stat(s.students, t("st_students"))}${stat(s.admins, t("st_admins"))}${stat(`${s.avg_progress}%`, t("st_avg"))}</div>

    <section class="card"><h2>${t("users")}</h2><div class="scroll"><table class="table">
      <thead><tr><th>${t("col_name")}</th><th>${t("col_user")}</th><th>${t("col_role")}</th><th>${t("col_progress")}</th><th>${t("col_quizzes")}</th><th>${t("col_attendance")}</th>
        <th>${t("col_passed")}</th><th>${t("col_cert")}</th><th>${t("col_actions")}</th></tr></thead>
      <tbody>${u.users.map((x) => userRow(x, me.id)).join("")}</tbody></table></div></section>

    <div class="grid2">
      <section class="card"><h2>${t("create_user")}</h2>
        <form data-form="create-user" class="stack">
          <label>${t("full_name")} <input name="name" required minlength="2" maxlength="80"></label>
          <label>${t("username")} <input name="username" required minlength="3" maxlength="32"></label>
          <label>${t("pw_8")} <input name="password" type="password" required minlength="8"></label>
          <label>${t("col_role")} <select name="role"><option value="student">${t("role_student")}</option><option value="admin">${t("role_admin")}</option></select></label>
          <div><button class="btn" type="submit">${t("create_user")}</button></div>
        </form></section>
      <section class="card"><h2>${t("announcements")}</h2>
        <form data-form="announcement" class="stack">
          <label>${t("ann_title")} <input name="title" required minlength="3" maxlength="120"></label>
          <label>${t("ann_msg")} <textarea name="body" required rows="3" maxlength="3000"></textarea></label>
          <div><button class="btn" type="submit">${t("publish")}</button></div>
        </form>
        <div style="margin-top:1rem">${ann.announcements.map((x) => `
          <div class="row" style="justify-content:space-between;border-top:1px solid var(--line);padding:.5rem 0">
            <span><b>${esc(x.title)}</b></span>
            <button class="btn small danger" data-action="del-announcement" data-id="${x.id}">${t("delete")}</button></div>`).join("") || `<p class="muted">${t("no_announcements")}</p>`}</div>
      </section>
    </div>

    <section class="card"><h2>${t("library_admin")}</h2>
      <p class="muted">${t("library_admin_sub")}</p>
      <form data-form="resource" class="stack">
        <div class="inline">
          <label>${t("type_label")} <select name="kind"><option value="video">${t("video_specific")}</option><option value="material">${t("type_material")}</option><option value="link">${t("type_reference")}</option></select></label>
          <label>${t("week")} <select name="week"><option value="">${t("module_wide")}</option>${weekOptions}</select></label>
          <label>${t("module_label")} <select name="module_slug"><option value="">${t("none")}</option>${modOptions}</select></label>
        </div>
        <label>${t("title")} <input name="title" required minlength="3" maxlength="120"></label>
        <label>${t("link_label")} <input name="url" maxlength="500" placeholder="https://www.youtube.com/watch?v=..."></label>
        <label>${t("notes_label")} <textarea name="body" rows="4" maxlength="8000"></textarea></label>
        <div><button class="btn" type="submit">${t("add_library")}</button></div>
      </form>
      <div class="scroll" style="margin-top:1rem"><table class="table">
        <thead><tr><th>${t("type_label")}</th><th>${t("title")}</th><th>${t("week")}</th><th></th></tr></thead>
        <tbody>${res.resources.map((r) => `<tr><td>${esc(r.kind)}</td><td>${esc(r.title)}</td>
          <td>${r.week ? `W${r.week}` : esc(r.module_slug || t("general"))}</td>
          <td class="actions"><button class="btn small danger" data-action="del-resource" data-id="${r.id}">${t("delete")}</button></td></tr>`).join("")}</tbody>
      </table></div>
    </section>

    <section class="card"><h2>${t("timetable_admin")}</h2>
      <div class="grid2">
        <form data-form="bulk-sessions" class="stack">
          <h3>${t("gen_26")}</h3>
          <label>${t("week1_date")} <input type="date" name="start_date" required></label>
          <div class="inline">
            <label>${t("start")} <input type="time" name="start_time" required></label>
            <label>${t("end")} <input type="time" name="end_time" required></label>
          </div>
          <label>${t("location")} <input name="location" maxlength="120"></label>
          <div><button class="btn" type="submit">${t("generate")}</button> <small class="muted">${t("gen_hint")}</small></div>
        </form>
        <form data-form="add-session" class="stack">
          <h3>${t("add_single")}</h3>
          <div class="inline">
            <label>${t("week")} <select name="week">${weekOptions}</select></label>
            <label>${t("date")} <input type="date" name="date" required></label>
          </div>
          <div class="inline">
            <label>${t("start")} <input type="time" name="start_time" required></label>
            <label>${t("end")} <input type="time" name="end_time" required></label>
          </div>
          <label>${t("location")} <input name="location" maxlength="120"></label>
          <div><button class="btn" type="submit">${t("add_session")}</button></div>
        </form>
      </div>
      <div class="scroll" style="margin-top:1rem"><table class="table">
        <thead><tr><th>${t("week")}</th><th>${t("session")}</th><th>${t("date")}</th><th>${t("time")}</th><th>${t("col_actions")}</th></tr></thead>
        <tbody>${ses.sessions.map((s) => `<tr class="${s.is_past ? "past" : ""}"><td>W${s.week}</td><td>${esc(s.title)}</td>
          <td>${esc(s.date)}</td><td>${esc(s.start_time)}–${esc(s.end_time)}</td>
          <td class="actions"><button class="btn small blue" data-action="roster" data-id="${s.id}">${t("attendance_btn")}</button>
          <button class="btn small danger" data-action="del-session" data-id="${s.id}">${t("delete")}</button></td></tr>`).join("")
          || `<tr><td colspan="5">${t("no_sessions")}</td></tr>`}</tbody></table></div>
      <div id="roster"></div>
    </section>

    <section class="card"><h2>${t("review_queue")}</h2>
      <p class="muted">${t("review_sub")}</p>
      ${a.assignments.map(reviewCard).join("") || `<p class="muted">${t("no_assignments")}</p>`}
    </section>`;
}

async function loadRoster(sessionId) {
  const d = await api("GET", `/api/admin/sessions/${sessionId}/attendance`);
  const box = document.getElementById("roster");
  if (!box) return;
  box.innerHTML = `
    <h3 style="margin-top:1rem">${t("roster", { n: d.session.week, d: esc(d.session.date) })}</h3>
    <div class="row" style="margin-bottom:.6rem">
      <button class="btn small blue" data-action="mark-all" data-id="${sessionId}">${t("mark_all")}</button>
    </div>
    <form data-form="attendance" data-id="${sessionId}" class="stack">
      <div class="scroll"><table class="table"><thead><tr><th>${t("col_name")}</th><th>${t("status")}</th></tr></thead><tbody>
      ${d.roster.map((r) => `<tr><td>${esc(r.name)} <small class="muted">(${esc(r.username)})</small></td><td>
        <select data-user="${r.user_id}">
          <option value="" ${!r.status ? "selected" : ""}>${t("set_status")}</option>
          <option value="present" ${r.status === "present" ? "selected" : ""}>${t("present")}</option>
          <option value="late" ${r.status === "late" ? "selected" : ""}>${t("late")}</option>
          <option value="absent" ${r.status === "absent" ? "selected" : ""}>${t("absent")}</option>
        </select></td></tr>`).join("") || `<tr><td colspan="2">${t("no_students")}</td></tr>`}
      </tbody></table></div>
      <div><button class="btn" type="submit">${t("save_attendance")}</button></div>
    </form>`;
  box.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

/* ------------------------------------------------------- login screen */

function authView(mode) {
  const reg = mode === "register";
  const error = new URLSearchParams(location.hash.split("?")[1] || "").get("error");
  const errorText = error ? t(`oauth_error_${error}`) : "";
  app.innerHTML = `
    <div class="auth-page">
      <div class="auth-bg" aria-hidden="true"></div>
      <div class="auth-top">${langSwitch()}</div>
      <section class="auth-card">
        <div class="term"><b>$</b> ${t("auth_access")}<span class="cursor">_</span></div>
        <div class="auth-badge">${LOGO_SVG}</div>
        <div class="auth-kicker">${t("auth_kicker")}</div>
        <h1>${t("auth_title1")}<br><span class="red">${t("auth_title2")}</span></h1>
        <p class="auth-sub">${t("auth_sub")}</p>
        ${errorText && !errorText.startsWith("oauth_error_") ? `<p class="auth-error">${esc(errorText)}</p>` : ""}
        <div class="auth-tabs">
          <a href="#/login" class="${reg ? "" : "on"}">${t("tab_login")}</a>
          <a href="#/register" class="${reg ? "on" : ""}">${t("tab_register")}</a>
        </div>
        ${reg ? `
          <form data-form="register" class="auth-form">
            <label><span>${t("full_name")}</span><input name="name" required minlength="2" maxlength="80" autocomplete="name" placeholder="${t("name_ph")}"></label>
            <label><span>${t("username")}</span><input name="username" required minlength="3" maxlength="32" autocomplete="username" placeholder="${t("username_ph")}"></label>
            <label><span>${t("email_label")}</span><input name="email" type="email" required maxlength="254" autocomplete="email" placeholder="you@example.com"></label>
            <label><span>${t("phone_label")}</span><input name="phone" required maxlength="20" autocomplete="tel" placeholder="03XX XXXXXXX"></label>
            <label><span>${t("cnic_label")}</span><input name="cnic" required maxlength="15" inputmode="numeric" placeholder="35202-1234567-1"></label>
            <label><span>${t("password_hint")}</span><input name="password" type="password" required minlength="8" autocomplete="new-password" placeholder="••••••••"></label>
            <button class="btn" type="submit">${t("create_account")}</button>
          </form>` : `
          <form data-form="login" class="auth-form">
            <label><span>${t("username")}</span><input name="username" required autocomplete="username" placeholder="${t("username")}"></label>
            <label><span>${t("password")}</span><input name="password" type="password" required autocomplete="current-password" placeholder="••••••••"></label>
            <button class="btn" type="submit">${t("authenticate")}</button>
          </form>`}
        <div class="oauth-divider"><span>${t("or_continue")}</span></div>
        <div id="oauth-buttons" class="oauth-buttons"></div>
        <p class="auth-foot">${t("auth_foot")}</p>
        <p class="auth-foot"><a href="#/verify">${t("verify_portal_link")}</a></p>
      </section>
      ${footer()}
    </div>`;
  loadSignInOptions();
}

/* ------------------------------------------------------------ router */

const PAGES = { dashboard, tracks, modules, weeks, week, library, projects, quizzes, assignments, timetable,
  certificate, assessment, roadmap, tools, certs, careers, admin, settings };

const NAV = [
  ["dashboard", "nav_dashboard"], ["tracks", "nav_tracks"], ["modules", "nav_modules"], ["weeks", "nav_weeks"],
  ["library", "nav_library"], ["projects", "nav_projects"], ["quizzes", "nav_quizzes"],
  ["assignments", "nav_assignments"], ["timetable", "nav_timetable"], ["certificate", "nav_certificate"],
  ["assessment", "nav_assessment"], ["roadmap", "nav_roadmap"], ["tools", "nav_tools"],
  ["certs", "nav_certs"], ["careers", "nav_careers"],
];

function shell(me, body, active) {
  const nav = NAV.concat(me.role === "admin" ? [["admin", "nav_admin"]] : []).concat([["settings", "nav_settings"]]);
  return `
    <div class="layout">
      <aside class="side">
        ${brandHtml()}
        ${langSwitch()}
        <nav>${nav.map(([key, label]) => `<a href="#/${key}" class="${active === key ? "on" : ""}">${t(label)}</a>`).join("")}</nav>
        <div class="me">${esc(me.name)} · ${esc(me.role)}<br><button class="linkbtn" data-action="logout">${t("logout")}</button></div>
      </aside>
      <main class="main">${body}${footer()}</main>
    </div>`;
}

async function route() {
  const parts = (location.hash || "#/dashboard").slice(2).split("/");
  const name = (parts[0] || "dashboard").split("?")[0];
  const arg = parts[1];
  if (name === "login" || name === "register") return authView(name);
  if (name === "verify") return verifyView(arg);
  if (name === "badge") return badgePublicView(arg);

  let me;
  try {
    me = (await api("GET", "/api/me")).user;
  } catch (_) {
    return authView("login");
  }
  S.me = me;
  if (name === "admin" && me.role !== "admin") {
    app.innerHTML = shell(me, `<section class="card bad"><h2>${t("admin_only")}</h2><p>${t("admin_only_text")}</p></section>`, name);
    return;
  }
  const page = PAGES[name] || PAGES.dashboard;
  app.innerHTML = shell(me, `<p class="loading">${t("loading")}</p>`, name);
  try {
    const body = await page(arg, me);
    app.innerHTML = shell(me, body, name);
    if (name === "modules") filterModules();
    if (name === "library") filterLibrary();
    if (name === "assessment") calcGrade();
    window.scrollTo(0, 0);
  } catch (err) {
    if (err.status === 401) return authView("login");
    app.innerHTML = shell(me, `<section class="card bad"><h2>${t("something_wrong")}</h2><p>${esc(err.message)}</p></section>`, name);
  }
}

function filterModules() {
  const q = val("modSearch");
  const phase = document.getElementById("modPhase")?.value || "";
  document.querySelectorAll(".mcard").forEach((el) => {
    el.hidden = !(el.dataset.text.includes(q) && (!phase || el.dataset.phase === phase));
  });
}

/* ------------------------------------------------- actions & forms */

const actions = {
  lang(el) {
    LANG = el.dataset.l === "ur" ? "ur" : "en";
    try { localStorage.setItem("vc_lang", LANG); } catch (_) { /* storage blocked */ }
    applyLang();
    route();
  },
  async logout() {
    await api("POST", "/api/logout");
    S.content = null;
    location.hash = "#/login";
    route();
  },
  async toggle(el) {
    await api("PUT", "/api/progress", { item_key: el.dataset.key, completed: el.dataset.done !== "true" });
    route();
  },
  async claim() {
    const r = await api("POST", "/api/certificate/claim");
    toast(t("cert_issued", { c: r.certificate.code }));
    route();
  },
  print() { window.print(); },
  async "issue-cert"(el) {
    await api("POST", `/api/admin/users/${el.dataset.id}/certificate`);
    toast(t("cert_issued_admin"));
    route();
  },
  async "reset-user"(el) {
    const pw = prompt(t("reset_prompt"));
    if (!pw) return;
    await api("POST", `/api/admin/users/${el.dataset.id}/reset`, { password: pw });
    toast(t("reset_done"));
  },
  async "delete-user"(el) {
    if (!confirm(t("confirm_delete_user", { name: el.dataset.name }))) return;
    await api("DELETE", `/api/admin/users/${el.dataset.id}`);
    toast(t("user_deleted"));
    route();
  },
  async "del-session"(el) {
    if (!confirm(t("confirm_session"))) return;
    await api("DELETE", `/api/admin/sessions/${el.dataset.id}`);
    route();
  },
  async roster(el) { await loadRoster(el.dataset.id); },
  async "mark-all"(el) {
    await api("POST", `/api/admin/sessions/${el.dataset.id}/attendance`, { mark_all: "present" });
    toast(t("all_present"));
    await loadRoster(el.dataset.id);
  },
  async "del-announcement"(el) {
    if (!confirm(t("confirm_ann"))) return;
    await api("DELETE", `/api/announcements/${el.dataset.id}`);
    route();
  },
  async "del-resource"(el) {
    if (!confirm(t("confirm_lib"))) return;
    await api("DELETE", `/api/admin/resources/${el.dataset.id}`);
    toast(t("lib_removed"));
    route();
  },
};

const forms = {
  async login(f) {
    await api("POST", "/api/login", { username: v(f, "username"), password: f.elements.password.value });
    location.hash = "#/dashboard";
    route();
  },
  async register(f) {
    await api("POST", "/api/register", { name: v(f, "name"), username: v(f, "username"),
      password: f.elements.password.value });
    location.hash = "#/dashboard";
    route();
  },
  async "change-password"(f) {
    await api("POST", "/api/change-password", { current_password: f.elements.current.value,
      new_password: f.elements.new.value });
    f.reset();
    toast(t("password_changed"));
  },
  async quiz(f) {
    const quizId = Number(f.dataset.quiz);
    const answers = [...f.querySelectorAll("[data-qid]")].map((fs) => {
      const checked = fs.querySelector("input:checked");
      return checked ? Number(checked.value) : null;
    });
    const r = await api("POST", "/api/quizzes", { quiz_id: quizId, answers });
    renderQuizResult(quizId, r);
  },
  async assignment(f) {
    const file = f.elements.file.files[0];
    const payload = { week: Number(f.elements.week.value), title: v(f, "title"), body: f.elements.body.value };
    if (file) {
      if (file.size > 8 * 1024 * 1024) throw new Error(t("file_too_big"));
      payload.filename = file.name;
      payload.file_base64 = await readBase64(file);
    }
    await api("POST", "/api/assignments", payload);
    toast(t("submitted"));
    location.hash = "#/assignments";
    route();
  },
  async "create-user"(f) {
    await api("POST", "/api/admin/users", { name: v(f, "name"), username: v(f, "username"),
      password: f.elements.password.value, role: f.elements.role.value });
    toast(t("user_created"));
    f.reset();
    route();
  },
  async announcement(f) {
    await api("POST", "/api/announcements", { title: v(f, "title"), body: v(f, "body") });
    toast(t("ann_published"));
    route();
  },
  async resource(f) {
    const weekRaw = f.elements.week.value;
    await api("POST", "/api/admin/resources", {
      kind: f.elements.kind.value,
      title: v(f, "title"),
      url: v(f, "url"),
      body: f.elements.body.value,
      week: weekRaw === "" ? null : Number(weekRaw),
      module_slug: f.elements.module_slug.value || null,
    });
    toast(t("lib_added"));
    route();
  },
  async "bulk-sessions"(f) {
    await api("POST", "/api/admin/sessions/bulk", {
      start_date: v(f, "start_date"), start_time: v(f, "start_time"),
      end_time: v(f, "end_time"), location: v(f, "location") });
    toast(t("sessions_generated"));
    route();
  },
  async "add-session"(f) {
    await api("POST", "/api/admin/sessions", {
      week: Number(f.elements.week.value), date: v(f, "date"), start_time: v(f, "start_time"),
      end_time: v(f, "end_time"), location: v(f, "location") });
    toast(t("session_added"));
    route();
  },
  async grade(f) {
    const raw = v(f, "grade");
    await api("POST", `/api/admin/assignments/${f.dataset.id}/grade`, {
      status: f.elements.status.value,
      grade: raw === "" ? null : Number(raw),
      feedback: f.elements.feedback.value,
    });
    toast(t("review_saved"));
    route();
  },
  async attendance(f) {
    const records = [...f.querySelectorAll("select[data-user]")].map((s) => ({
      user_id: Number(s.dataset.user), status: s.value || null }));
    await api("POST", `/api/admin/sessions/${f.dataset.id}/attendance`, { records });
    toast(t("attendance_saved"));
    await loadRoster(f.dataset.id);
  },
};

document.addEventListener("click", async (e) => {
  const el = e.target.closest("[data-action]");
  if (!el || !actions[el.dataset.action]) return;
  try {
    await actions[el.dataset.action](el);
  } catch (err) {
    toast(err.message, false);
  }
});

document.addEventListener("submit", async (e) => {
  const form = e.target;
  const kind = form.dataset.form;
  if (!kind || !forms[kind]) return;
  e.preventDefault();
  try {
    await forms[kind](form);
  } catch (err) {
    toast(err.message, false);
  }
});

document.addEventListener("input", (e) => {
  if (e.target.id === "modSearch" || e.target.id === "modPhase") filterModules();
  if (e.target.id === "libSearch") filterLibrary();
  if (e.target.matches("[data-calc]")) calcGrade();
});

document.addEventListener("change", (e) => {
  if (e.target.id === "modPhase") filterModules();
  if (e.target.id === "libKind" || e.target.id === "libModule") filterLibrary();
  if (e.target.matches("input[type=radio]")) {
    const form = e.target.closest("form[data-form='quiz']");
    if (form) updateQuizProgress(form);
  }
});

window.addEventListener("hashchange", route);
route();
