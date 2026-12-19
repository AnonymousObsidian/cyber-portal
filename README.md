# VigilCore Academy

**Cyber Security Professional Programme**: a training portal from beginner to job-ready.

A complete, runnable portal for the 26-week Professional Cyber Security Programme.
It uses the Python standard library plus the `psycopg` driver from `requirements.txt`. The database is
Supabase PostgreSQL (see section 2j). `DATABASE_URL` is required to start the portal.

Features: English and Urdu interface, registration and login, a dashboard with notices and progress, the six modules,
26 weekly lessons, a library of YouTube videos, training materials and official references, seven portfolio
projects, six quizzes with instant marking, assignment upload with admin grading,
a timetable with attendance (with the 80% warning), a weighted assessment calculator,
certificates with a printable sheet, and a full admin panel.

---

## 1. Run it locally (one command)

Requires **Python 3.9 or newer** and a **PostgreSQL database** (for example Supabase; see section 2j).

1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Put your PostgreSQL connection string in `.env` in the project folder:
   ```
   DATABASE_URL=postgresql://...
   ```
   The server reads `.env` automatically when it starts. You can also set `DATABASE_URL` in your shell instead
   (`export DATABASE_URL="postgresql://..."`, or `$env:DATABASE_URL = "postgresql://..."` in PowerShell).
3. Start the portal:
   ```bash
   python3 server.py
   ```

Then open **http://localhost:8000**.

Or double-click a launcher (it reads `DATABASE_URL` from your environment):

- **Windows:** `start.bat`
- **macOS:** `start.command` (the first time, you may need to right-click and choose Open)
- **Linux:** `./start.sh`

On first start the portal creates the tables in PostgreSQL and seeds the programme content.

### Default logins (local only)

| Role    | Username  | Password      |
|---------|-----------|---------------|
| Admin   | `admin`   | `Admin@123`   |
| Student | `student` | `Student@123` |

Change these from **Account** after logging in. Set `ADMIN_PASSWORD` to choose a different admin password locally.

### Environment variables

| Variable | Default (local) | Purpose |
|---|---|---|
| `DATABASE_URL` | (required) | PostgreSQL connection string (Supabase transaction pooler). The portal does not start without it. |
| `HOST` | `127.0.0.1` | Interface to listen on. Use `0.0.0.0` only when you intend to allow other machines. |
| `PORT` | `8000` | Port |
| `DATA_DIR` | `./data` | Where uploaded files live (local and Docker) |
| `ADMIN_PASSWORD` | `Admin@123` locally | Admin password for first-time setup. Required in production. |
| `CREATE_DEMO_STUDENT` | `1` locally, `0` in production | Creates the `student` demo account on first start |
| `PRODUCTION` | unset | Set to `1` for online use. Disables default passwords and requires `ADMIN_PASSWORD`. |
| `COOKIE_SECURE` | unset | Set to `1` when served over HTTPS, so the session cookie is only sent over HTTPS |

---

## 2. Going online

The recommended setup is Docker with Caddy, which issues HTTPS certificates automatically.
You need a server with Docker and Docker Compose, a domain name pointing at it (an A record),
and ports 80 and 443 open.

1. Copy the project to the server and create the settings file:
   ```bash
   cp .env.example .env
   nano .env        # set DOMAIN, DATABASE_URL and a long, unique ADMIN_PASSWORD (12+ characters)
   ```
2. Start everything:
   ```bash
   docker compose up -d --build
   ```
3. Open `https://your-domain`. Log in as `admin` with the password from `.env`.

What the compose file does:

- The app runs with `PRODUCTION=1`, `COOKIE_SECURE=1` and `CREATE_DEMO_STUDENT=0`. **No demo account is created.**
- The app's port (8000) is **not published** to the host. Only Caddy's ports 80 and 443 are public.
- The database and uploads are stored in the named volume `portal-data`, so they survive restarts, rebuilds and updates.

> **Important:** In production, the admin account is created on the **first** start from `ADMIN_PASSWORD`.
> If you first ran the app locally and copied that database onto the server, the old `admin` and `student`
> accounts will still exist. Use a fresh volume (`docker compose down -v` before first real use), or delete
> the demo accounts from the Admin Panel.

### Checking it is alive

```bash
curl https://your-domain/healthz      # {"status": "ok"}
docker compose ps                      # the app container shows "healthy"
```

---

## 2b. Career tracks (beginner to advanced)

The **Career Tracks** page has five learning paths. Each has beginner, intermediate and advanced courses with topics and a hands-on task.

| Track | Who it is for |
|---|---|
| IT & Operating Systems | Everyone starting out: hardware, Windows and Linux, permissions, hardening, forensic artefacts |
| Networking | Addressing, routing, DNS and DHCP, firewalls, TLS and PKI, packet analysis, zero trust |
| SOC Analyst | Monitoring, log analysis, triage, EDR, SIEM correlation, threat hunting, incident handling |
| Security Engineer | Secure architecture, identity, cloud, secure coding, threat modelling, detection as code |
| GRC Expert | Risk, policy, NIST CSF, ISO/IEC 27001, Pakistan's regulatory context, audit, continuity, board reporting |

Students mark each course complete, which updates the track progress bar. Course content lives in `content.py` (`TRACKS` and `COURSES`).
The Pakistan regulatory course summarises themes only. Check the current official texts from PTA, PISF and the National Cyber Security Policy before relying on them.

## 2f. Certificates, transcript, OSINT, and admin editing

- **Track certificates:** when every course in a track is complete, a certificate for that track is issued
  automatically, with its own verification code. Verify it at `#/verify/PCSP-XXXXXXXX`.
- **Course transcript:** the certificate page lists completed courses and track certificates, and it updates as
  students complete courses. The programme certificate also names the completed tracks.
- **OSINT & Dark Web Intelligence track (new):** six courses, from fundamentals to threat actor profiling. The dark
  web course covers safe, legal research only: no marketplaces, no purchases, no contact with sellers.
- **Badge sharing:** every earned badge has a share button (X, LinkedIn, Facebook, WhatsApp, copy link).
  Sharing is text plus a link to the portal. Badge images are not generated.
- **Admin content editor:** edit any lesson (title, topics line by line, lab task, evidence) and any course (title,
  summary, topics, hands-on task). Add or delete CTF challenges. Changes reach students straight away, and new CTF
  challenges appear on their pages within 15 seconds.
- **Existing installs:** new courses are added once on restart. Admin edits are never overwritten by seeding.

## 2a. Videos, materials and projects

- **Library** (Student and Admin): every video, training material and reference link, filterable by type and module.
  Weekly lessons show that week's video and materials. Module pages show module-wide materials.
- **Videos open directly.** A video entry is a link to one specific video. The app does not ship with video links, because
  the author could not verify current YouTube video IDs. To add one: sign in as admin, open **Admin Panel > Library**,
  choose *Video (link to a specific video)*, pick the week, and paste the link (watch, youtu.be or shorts).
  The video plays on the lesson page and also opens in a new tab. Search-results pages are rejected, and any old
  search-link entries are removed on startup.
- **Materials:** cheat sheets and templates are stored as text and can be edited from the same Library form.
- **Projects:** seven portfolio projects (edit `content.py` to change them). Each has a brief, deliverables and skills,
  and links straight to the evidence submission for that week.

## 2b. Career tracks (beginner to advanced)

The **Career Tracks** page has five learning paths. Each has beginner, intermediate and advanced courses with topics and a hands-on task.

| Track | Who it is for |
|---|---|
| IT & Operating Systems | Everyone starting out: hardware, Windows and Linux, permissions, hardening, forensic artefacts |
| Networking | Addressing, routing, DNS and DHCP, firewalls, TLS and PKI, packet analysis, zero trust |
| SOC Analyst | Monitoring, log analysis, triage, EDR, SIEM correlation, threat hunting, incident handling |
| Security Engineer | Secure architecture, identity, cloud, secure coding, threat modelling, detection as code |
| GRC Expert | Risk, policy, NIST CSF, ISO/IEC 27001, Pakistan's regulatory context, audit, continuity, board reporting |

Students mark each course complete, which updates the track progress bar. Course content lives in `content.py` (`TRACKS` and `COURSES`).
The Pakistan regulatory course summarises themes only. Check the current official texts from PTA, PISF and the National Cyber Security Policy before relying on them.

## 2f. Certificates, transcript, OSINT, and admin editing

- **Track certificates:** when every course in a track is complete, a certificate for that track is issued
  automatically, with its own verification code. Verify it at `#/verify/PCSP-XXXXXXXX`.
- **Course transcript:** the certificate page lists completed courses and track certificates, and it updates as
  students complete courses. The programme certificate also names the completed tracks.
- **OSINT & Dark Web Intelligence track (new):** six courses, from fundamentals to threat actor profiling. The dark
  web course covers safe, legal research only: no marketplaces, no purchases, no contact with sellers.
- **Badge sharing:** every earned badge has a share button (X, LinkedIn, Facebook, WhatsApp, copy link).
  Sharing is text plus a link to the portal. Badge images are not generated.
- **Admin content editor:** edit any lesson (title, topics line by line, lab task, evidence) and any course (title,
  summary, topics, hands-on task). Add or delete CTF challenges. Changes reach students straight away, and new CTF
  challenges appear on their pages within 15 seconds.
- **Existing installs:** new courses are added once on restart. Admin edits are never overwritten by seeding.

## 2a. Videos, materials and projects

- **Library** (Student and Admin): every video, training material and reference link, filterable by type and module.
  Weekly lessons show that week's video and materials. Module pages show module-wide materials.
- **Videos:** each week ships with a YouTube *search* link, because the app cannot verify specific video IDs.
  To embed a real lesson, sign in as admin, open **Admin Panel > Library**, choose *Video*, set the week, and paste a
  YouTube link (watch, youtu.be or shorts). It embeds through youtube-nocookie.com. Only YouTube frames are allowed by the
  Content Security Policy.
- **Materials:** cheat sheets and templates are stored as text and can be edited from the same Library form.
- **Projects:** seven portfolio projects (edit `content.py` to change them). Each has a brief, deliverables and skills,
  and links straight to the evidence submission for that week.

## 2c. English and Urdu

Use the **English / اردو** switch in the sidebar, or on the login screen. The choice is remembered in the browser.
Urdu switches the layout to right-to-left.

- The interface, navigation, forms and messages are fully translated.
- Module, track, course, lesson, career, phase and resource titles and summaries are translated (`content_ur.py`).
- Still in English: CTF challenge text, quiz questions and explanations, topic lists, lab tasks and evidence text, and the wording of
  API error messages. Translating these is a natural next step.
- Urdu text uses the operating system's Urdu fonts (for example Urdu Typesetting on Windows, Geeza Pro on macOS,
  Noto Nastaliq Urdu on Linux). The app loads no external fonts. Install one of those fonts if Urdu looks wrong.
- The Urdu translations were written for this project. Have a native-speaking reviewer check them before launch.

## Owner

The footer on every page reads **Owned by Eclipox**. Change the text in `static/app.js` (the `footer` entry in `T`).

## 2d. Badges, CTF Arena, certificate sharing, live updates

- **Badges:** a badge for every completed week (26), each module (6), each career track (5), your certificate, and CTF
  milestones (first flag, five flags, all flags). A toast announces each new badge. Open the **Badges** page to see them all.
- **Auto-updating pages:** the CTF Arena leaderboard and the Live Updates page refresh in the background (every 15 and 60 seconds). Only the live part redraws, so a student typing a flag keeps what they typed. Background refresh pauses when the browser tab is hidden.
- **CTF Arena:** eight real-world style challenges: Base64 decoding, SSH log triage, ROT13, cracking an MD5 hash with a
  wordlist, an over-permissive cloud bucket policy, an Nmap scan, a look-alike phishing domain, and a Base64 PowerShell
  `-EncodedCommand`. Students submit flags for points, and a leaderboard shows the top students.
  Links to real CTF platforms (picoCTF, OverTheWire, PortSwigger, TryHackMe, Hack The Box, CyberDefenders) are on the page.
  **Note:** flags are stored as SHA-256 hashes in the database, but the plain flags are in `content.py`. Anyone who can
  read the server's source can read them, so keep the deployed copy private.
- **Certificate sharing:** after a certificate is issued, the certificate page shows share buttons for LinkedIn (Add to
  profile, with the certificate fields filled in), X, Facebook and WhatsApp, plus a copy-link button.
  Each certificate has a public verification page at `#/verify/PCSP-XXXXXXXX` that anyone can open without logging in.
  **Limit:** the app cannot post to social networks on a student's behalf. Posting directly needs each platform's API
  and app approval. Platforms that do not accept links (such as Instagram) need the PDF or image uploaded by hand.
- **Live Updates:** the **World news** tab shows items from the RSS/Atom feeds listed in `NEWS_FEEDS`. The default is the
  official CISA cybersecurity advisories feed (`https://www.cisa.gov/cybersecurity-advisories/all.xml`). The server
  refreshes feeds every `NEWS_REFRESH_MINUTES` (default 10), and the page itself refreshes every minute without reloading. Set it to 0 to refresh only on demand. Admins can refresh
  from the admin panel. Unreachable feeds are reported without stopping the app. Only http and https links are kept.
  Add more feeds as a comma-separated list.
- **Hackathons & CTFs:** the events tab lists hackathons and CTF competitions. Seeded entries come from published event
  pages (Mountain West Cyber Challenge 2027, XPLOITX 2.0, Microsoft x WiCyS CTF 2027, @Hack 2027, IEEE SA Cybersecurity
  Hackathon 2027, MITRE eCTF 2027, TU Delft CTF 2027). **Dates change, so check each event page.** Admins add and remove
  events in the admin panel.

## 2e. Recommended English channels

The Library lists 14 recommended English-language YouTube channels, grouped by module: Professor Messer, NetworkChuck,
David Bombal, Black Hills Information Security, Hak5, 13Cubed, John Hammond, The Cyber Mentor, IppSec, Null Byte,
LiveOverflow, Cyberspatial and Day Cyberwox. Where the channel address could not be confirmed, the link is a YouTube
search for the channel name. Check each one once, and replace it with the channel address in **Admin Panel > Library**
if you prefer. Channel links are not lesson-specific videos. Lesson videos still come from the per-week video checklist.

Seeded items are applied once. An admin can delete any of them, and the deletion persists across restarts.

## 2e. Video links

The library accepts only direct links to a specific video or lesson page. Two verified Professor Messer subnetting lesson
pages are seeded for Week 4. Admins can add more in **Admin Panel > Library** by pasting the exact link.
YouTube links embed on the lesson page. Other links open in a new tab.

## 2g. Database, sign-in, and certificate verification

**Where the data lives.** All learner, course and assessment data is stored in PostgreSQL. The portal
uses Supabase PostgreSQL (see section 2j) and does not start without `DATABASE_URL`. Uploaded files (student
submissions and internship files) are stored on the server's disk in `data/uploads`, or in Supabase Storage
when `SUPABASE_URL` and `SUPABASE_SERVICE_KEY` are set. Main tables:

| Table | Holds |
|---|---|
| `users` | name, username, email, phone, ID card number, role, approval status, password hash (local accounts) |
| `oauth_accounts` | Gmail and GitHub identities linked to a user |
| `enrollments` | who is enrolled in the programme, when, and by which route (form, GitHub, Google, existing) |
| `progress`, `quiz_results`, `quiz_sessions`, `attendance`, `assignments` | learning and assessment records |
| `certificates`, `track_certificates`, `badges_issued` | certificates and badges, with verification codes |
| `ctf_challenges`, `ctf_solves` | CTF challenges (flags stored as SHA-256 hashes) and solves |
| `internship_*` | internship settings, tasks, applications and submissions |
| `resources`, `courses`, `lessons`, `events`, `news_items` | the library, course content and live updates |
| `audit_log` | admin actions, including every reveal of an ID card number |

**Export.** Admins can download every learner record as one CSV file from the admin panel
(`/api/admin/export/users.csv`). Back up regularly with `scripts/backup.py`.

**Sign in with Gmail or GitHub.** Enrolment happens automatically on first sign-in. The buttons appear only when the server
has the matching client ID and secret.
1. GitHub: Settings > Developer settings > OAuth Apps > New. Callback URL: `https://YOUR-DOMAIN/api/oauth/github/callback`.
2. Google: Google Cloud Console > APIs & Services > Credentials > OAuth client ID (Web). Redirect URI:
   `https://YOUR-DOMAIN/api/oauth/google/callback`.
3. Put the client IDs and secrets in `.env` and restart. Set `PUBLIC_URL` to the public address of the site.
A Google account is linked only when Google confirms its email address. A GitHub account is linked only to its verified primary email.
If a learner's Gmail or GitHub email matches an existing account, the two are linked rather than duplicated.

**Certificate verification portal.** Anyone can check a certificate at `#/verify`, without signing in. They enter the code
(`PCSP-XXXXXXXX`) and see the holder, the programme or track, the issue date, the issuer, and the signatory.

**Signatory.** Certificates are signed by **Ahmed Ali, Chief Executive Officer, Eclipox**. The signature image is
`static/signature.png`. Only use a signature the signatory has approved for this purpose. To change the signatory, edit
`PROGRAMME["signatory"]` in `content.py` and replace `static/signature.png`.

**Guides.** `static/docs/TRAINING_GUIDE.md` is generated from the portal's content by `scripts/build_guide.py`. Run it
again after you change lessons or courses in `content.py`. It never includes CTF flags. `PORTFOLIO_GUIDE.md` and
`GITHUB_SHOWCASE_GUIDE.md` are written guides. They are linked from the Projects page.

**Production database.** PostgreSQL on Supabase (section 2j). Keep the database and the uploads folder backed up.

## 2h. Registration, approval, quizzes, internship, badges, news

**Registration and approval.** A learner registers with full name, username, email, phone number and ID card number
(CNIC, 13 digits). The registration appears in **Admin Panel > Registrations awaiting approval**. Identity numbers are
masked in the list. An admin can reveal them, and every reveal is written to the audit log. Approving the registration
opens the course. Rejecting it ends the session. Learners who sign in with Gmail or GitHub complete their identity details
on the Account page before approval.

**Personal quizzes.** Every quiz attempt draws five questions for that learner, from a question bank and a set of
randomised question generators (subnet, CIDR, Base64, Caesar, hash length, ports, CVSS, OSI, Windows event IDs).
Two learners, or one learner on two attempts, do not get the same set. Answers are stored and checked on the server.
Each quiz session can be submitted once.

**Six-month internship.** The admin sets the programme details shown to learners: title, duration, guidelines, trainer
name, phone and email. There are eighteen tasks across six months. Learners apply after approval, upload a file for each
task, and the admin reviews each one. When all eighteen are approved, the internship is marked complete. The portal shows
the trainer's phone and email to approved learners.

**Badges.** Each earned badge can be downloaded as a PNG, and shared as a public link (`#/badge/TOKEN`) that anyone can
open without signing in. The public page shows the badge, the holder's name, the date and the issuer.

**Certificate preview.** Until a learner earns the professional certificate, the certificate page shows a sample with
the watermark "SAMPLE · NOT A VALID CERTIFICATE". The printed sample carries the watermark too. Only a real, issued
certificate has no watermark.

**Live updates.** News is grouped into categories: cyber attacks, vulnerabilities, AI and security, policy, and general.
The server refreshes the configured feeds every 10 minutes. The default feeds are BleepingComputer, Krebs on Security,
The Hacker News, CISA advisories and Microsoft's Security Update Guide. These addresses were confirmed in published
feed directories, but please check each one once from your server. AI-security news needs a feed I could not verify, so
add one with `NEWS_FEEDS=ai|https://...`, or post items with the admin news form.

**Where the data comes from.** Every item a learner sees is served by your server from your database. The server fetches
news feeds itself, so the browser never contacts a news site. The only outside links are the ones a learner clicks
(YouTube, social share buttons, news articles, official documentation), plus the YouTube player on lesson pages,
which uses the privacy-enhanced domain.

## 2i. Security: what was tested, what was fixed, what is not covered

Automated tests in `tests/test_security_and_flows.py` attack the running server. They try SQL injection on login, brute
force, path traversal to the server's source, disguised executables on upload (renamed binaries are detected by their
file signature), access to other learners' files and admin routes, cross-site form posts, oversized requests, malformed
input, missing headers, cookie flags, and data exposure in API responses. The suite currently passes.

Problems the tests found and that are now fixed:
- Failed sign-ins were rolled back, so the account lockout never engaged. Fixed.
- Learners could submit work before admin approval. Every course action now checks approval on the server.

Hardening added: account lockout after eight failed sign-ins (15 minutes), a per-address limit on sign-in and sign-up
attempts (set `TRUST_PROXY=1` behind Caddy so the real client address is used), a password policy (letters and digits,
no common passwords), duplicate ID-number and email protection, executable detection on every upload route,
Permissions-Policy, COOP and X-Permitted-Cross-Domain-Policies headers.

**Not covered:** these are automated checks, not an independent penetration test. Before launch, have a qualified tester
attack the live site. Identity numbers are masked in the interface and in exports, but they are stored in the database
in readable form. Protect the database with full-disk encryption and restricted file permissions. Field-level encryption
of ID numbers needs a key-management decision, and I have not added it.

## 2j. Database: Supabase PostgreSQL

**1. Create the project.** In Supabase, create a project and choose the region closest to your learners.
Save the database password somewhere safe. You cannot read it again.

**2. Get the connection string.** Open the project's **Connect** panel and copy the *Transaction pooler* string
(port 6543). It looks like this, with your project reference, region and password filled in:

    postgresql://postgres.YOUR_PROJECT_REF:YOUR_DB_PASSWORD@aws-0-YOUR_REGION.pooler.supabase.com:6543/postgres?sslmode=require

Put it in `.env` as `DATABASE_URL`. The `sslmode=require` part is required: Supabase only accepts encrypted
connections. The portal turns off server-side prepared statements, which the transaction pooler does not support.

**3. Start the portal.** On first start the portal creates every table in the `public` schema and loads the course
content, the quiz banks, the CTF challenges, the internship settings and the default news feeds. The admin account is
created from `ADMIN_PASSWORD` (see section 2).

**4. Lock down the public API.** Supabase exposes tables through an automatic API. The portal does not use it.
Open the Supabase **SQL Editor**, paste the contents of `scripts/supabase_lockdown.sql`, and run it once. This turns on
row-level security and removes access for the public `anon` and `authenticated` roles. The portal's own connection is
not affected. Check that it worked: the `users` table should not be readable with the public key.

**5. Move existing data.** If you ran an earlier version of the portal on SQLite, copy the old data to Supabase
once, while the old server is stopped:

    DATABASE_URL="postgresql://..." python3 scripts/sqlite_to_postgres.py data/portal.db

The script creates the schema in the target, refuses to write into a database that already holds learners (unless you
add `--replace`), keeps every row id, and resets the id counters so new rows do not clash with copied ones.

**6. Backups.** Supabase takes its own backups. Keep your own copy too:

    DATABASE_URL="postgresql://..." python3 scripts/backup.py

This needs `pg_dump` (the PostgreSQL client tools). Store the `.dump` file off the server. To restore:
`pg_restore --clean --no-owner -d "$DATABASE_URL" portal-YYYYMMDD-HHMMSS.dump`.

**7. Check it.** `curl https://YOUR-DOMAIN/healthz` should return `{"status": "ok", "database": "postgres"}`. The health
check runs a query against the database, so a broken connection shows up there.

**Testing against PostgreSQL.** The test suite needs a PostgreSQL server you can create databases on (a local one,
or a separate Supabase project that you do not use for learners). Set `TEST_DATABASE_URL` to its connection string.
Each test server gets its own fresh database, which is dropped afterwards. Never point the tests at the database that
holds real learners.

**Limits.** Supabase's free plan has connection and storage limits. If the cohort grows large, check the connection
limits on your plan. Uploaded files stay on the server's disk, which Docker keeps in the `portal-data` volume.
Supabase Storage could hold them instead, but that is a separate change.

## 2k. Deploying on Vercel (with Supabase)

Vercel runs the portal as a serverless function. The database (Supabase PostgreSQL, section 2j) and the uploads
(Supabase Storage, below) live outside Vercel, so nothing is lost between requests.

**What is already set up in the project**
- `api/index.py`: the entry point Vercel calls. It exports the request handler.
- `vercel.json`: sends every request to that entry point, includes the static site, and schedules the news refresh.
- `storage.py`: keeps uploads in a private Supabase Storage bucket when `SUPABASE_URL` is set.
- `.vercelignore`: keeps local data, tests and deployment files out of the function.

**1. Prepare Supabase**
- Create the database as in section 2j, and run `scripts/supabase_lockdown.sql` once after the first start.
- Create a **private** storage bucket named `vigilcore-uploads` (Storage > New bucket, Public off).
- Copy the project URL (Project Settings > API) and the **service_role** key. Keep the service key secret.

**2. Put the project on GitHub.** Vercel deploys from a Git repository. Create a repository and push the project folder
(not the `data/` folder). Keep `.env` out of Git.

**3. Import it in Vercel.** In the Vercel dashboard choose **Add New > Project**, pick the repository and keep the
default settings. Vercel reads `vercel.json` and `requirements.txt` automatically.

**4. Set the environment variables** (Project Settings > Environment Variables, for Production):

| Variable | Value |
|---|---|
| `DATABASE_URL` | the Supabase transaction-pooler string (port 6543, `sslmode=require`) |
| `PRODUCTION` | `1` |
| `ADMIN_PASSWORD` | a long, unique password (12+ characters) |
| `CREATE_DEMO_STUDENT` | `0` |
| `COOKIE_SECURE` | `1` |
| `TRUST_PROXY` | `1` (Vercel sets the client address header) |
| `PUBLIC_URL` | your site address, for example `https://your-project.vercel.app` |
| `DATA_DIR` | `/tmp/vigilcore-data` (the only writable folder on Vercel; temporary) |
| `SUPABASE_URL` | the project URL from step 1 |
| `SUPABASE_SERVICE_KEY` | the service_role key from step 1 |
| `MAX_UPLOAD_MB` | `3` (Vercel limits request bodies to about 4.5 MB, and uploads are sent as base64) |
| `CRON_SECRET` | a long random string. Vercel sends it when it runs the news refresh |
| `NEWS_FEEDS` | optional: your own feed list, for example `ai|https://...,policy|https://...` |

Add the Google and GitHub sign-in variables too if you use them (section 2g). Their callback URLs use `PUBLIC_URL`.

**5. Deploy and check.** Deploy from the dashboard, then open `https://YOUR-SITE/healthz`. It should return
`{"status": "ok", "database": "postgres"}`. The first request after a quiet period is slower while the function starts.

**What to know about Vercel**
- **News refresh:** the project runs a scheduled refresh at 06:00 UTC each day. Vercel's free plan allows only one
  cron run per day. On a paid plan, change the schedule in `vercel.json` (for example `*/10 * * * *` for every ten
  minutes). The refresh can also be triggered by sending `Authorization: Bearer <CRON_SECRET>` to `/api/cron/news`.
- **Upload size:** Vercel refuses request bodies above about 4.5 MB. Keep `MAX_UPLOAD_MB` at 3 on Vercel. Larger files
  need uploads sent straight to Supabase Storage, which is not built yet.
- **Function time:** each request may take up to 60 seconds (`maxDuration` in `vercel.json`). Check your plan's limit.
- **Background work:** the news refresher runs in a background thread on a normal server. Serverless functions do not
  keep threads running, so on Vercel the scheduled refresh does that job instead.
- **Logs:** request errors appear in the Vercel function logs, without learner data or passwords.

**Testing before you rely on it.** The routing, the cron endpoint and the Supabase Storage code are tested locally
against a stand-in for Supabase. I could not deploy to Vercel or contact your Supabase project from the test
environment, so the first deployment is the real check. Test sign-in, an upload and a download once after deploying.

## 3. Backups

Back up while the app is running. The script runs `pg_dump`, so you need `pg_dump` installed and `DATABASE_URL` set (section 2j).

**Docker:**
```bash
docker compose exec app python scripts/backup.py /data/backups
```
Then copy the files out with `docker compose cp app:/data/backups ./offsite-backups`.

**Local:**
```bash
python3 scripts/backup.py            # writes to ./backups
```

Each run writes `portal-YYYYMMDD-HHMMSS.dump` (the database) and `uploads-YYYYMMDD-HHMMSS.tar.gz`
(all student files). The newest 30 of each are kept (`BACKUP_KEEP` changes this).
**Copy backups off the server regularly**, because a backup on the same disk does not protect against disk loss.

### Restoring

1. Stop the app (`docker compose stop app`, or Ctrl+C locally).
2. Restore the database from the `.dump` file:
   ```bash
   pg_restore --clean --no-owner -d "$DATABASE_URL" portal-YYYYMMDD-HHMMSS.dump
   ```
3. Extract the uploads archive into the data directory so that `uploads/` is restored.
4. Start the app again.

---

## 4. Updating

```bash
git pull            # or copy the new files over the old ones, keeping .env
docker compose up -d --build
```

Your database lives on Supabase, so it is not affected by rebuilds. Uploaded files live in the `portal-data`
volume in Docker. Back up before every update. The database schema is created with `CREATE TABLE IF NOT EXISTS`,
so new installs get the full schema. Upgrading an existing database that gains new columns needs a manual
migration. Take a backup first.

Changing programme text: edit `content.py`. Existing databases keep their seeded content. To re-seed, back up,
then reset the Supabase database (which also deletes student data) or the `portal-data` volume (Docker).

---

## 5. Running the tests

```bash
TEST_DATABASE_URL="postgresql://..." python3 -m unittest discover -s tests -v
```

The tests need a PostgreSQL server you can create databases on. Each test server gets its own fresh database,
dropped afterwards. Never point `TEST_DATABASE_URL` at the database that holds real learners.

The tests start the real server, against a temporary PostgreSQL database, and check each acceptance scenario:
seeding and login, wrong passwords, 403 and 401 on admin routes, progress persistence, quiz best-score
and attempt tracking, the assignment flow (upload, rejected `.exe`, grading, owner-only download),
the 26-session timetable, attendance percentages with recalculation after deletion, the certificate gate
and format, validation, production mode (no default logins, admin password from the environment),
and data surviving a restart.

---

## 6. Pre-launch security checklist

- [ ] `ADMIN_PASSWORD` is set in `.env`, is 12+ characters, and is not reused anywhere else.
- [ ] `CREATE_DEMO_STUDENT=0` and `PRODUCTION=1` are set (the compose file sets these).
- [ ] The app is reached only through HTTPS (Caddy), and `COOKIE_SECURE=1` is set.
- [ ] Port 8000 is not open in the server firewall. Only 80 and 443 are.
- [ ] SSH (port 22) allows key-based login only, and the server OS and Docker are up to date.
- [ ] `.env` is not in version control, and its permissions are restricted (`chmod 600 .env`).
- [ ] Backups run on a schedule and are copied off the server. A restore has been tested at least once.
- [ ] Each instructor has a personal admin account. The shared `admin` account is then disabled or deleted.
- [ ] Student uploads are stored only in the data volume. Nothing is served from a public folder.
- [ ] Monitoring is in place for `/healthz` and disk space (uploads grow over time).
- [ ] Students know not to upload real customer data or live credentials as lab evidence.

---

## 7. How things are calculated

These choices are documented here so instructors can check them. Change the code if your policy differs.

- **Programme progress** = (completed weeks + completed modules) ÷ 32.
- **Attendance %** = (present + late) ÷ sessions held. A session is "held" once its date has passed, or
  once a mark has been recorded for that student. Late counts as attended. Deleting a session removes it
  from both the numerator and the denominator.
- **Quiz average** = the mean of each module quiz's *best* percentage across all six quizzes. A quiz that
  was never attempted counts as 0%.
- **Certificate eligibility** = all 26 weeks completed, all 6 modules completed, all 6 quizzes attempted,
  and a quiz average of 60% or more.
- **Assessment grade bands** (assumed; not specified in the brief): Distinction 85+, Merit 70+,
  Pass 60+, Refer below 60. These are in `content.py` as `GRADE_BANDS`.
- **Completion requirements** (80% attendance, all five Cisco badges, all weekly evidence, overall 60%)
  are shown as a checklist. They are not enforced automatically, because the certificate rule is the
  one specified for issuing certificates.

---

## 8. Project layout

```
server.py            Backend: HTTP server, database schema, auth, all API routes, seeding
db.py                Database layer: PostgreSQL (Supabase), with SQL translation
quizgen.py           Per-learner quiz generation (randomised, answers kept on the server)
requirements.txt     Python dependencies (psycopg, PostgreSQL driver)
content.py           Programme content: modules, 26 lessons, 30 quiz questions, certifications, careers
static/              Frontend: index.html, app.css, app.js (single-page app, no external resources)
tests/               Acceptance tests (run with unittest)
scripts/backup.py    Database (pg_dump) and uploads backup
scripts/sqlite_to_postgres.py  One-time copy of an old SQLite database into Supabase
scripts/supabase_lockdown.sql  Lock the public Supabase API out of learner data
Dockerfile           Production image (non-root user, health check)
docker-compose.yml   App + Caddy reverse proxy with automatic HTTPS
Caddyfile            HTTPS and reverse-proxy configuration
.env.example         Template for production settings
start.bat / start.sh / start.command   Double-click launchers
```

### API summary

All routes return JSON and expect `Content-Type: application/json` for request bodies.
Errors use the status codes 400 (validation), 401 (not logged in), 403 (admin only),
404 (not found), 409 (duplicate) and 413 (too large).

| Area | Routes |
|---|---|
| Auth | `POST /api/register`, `POST /api/login`, `POST /api/logout`, `GET /api/me`, `POST /api/change-password` |
| Content and progress | `GET /api/content`, `GET /api/progress`, `PUT /api/progress` |
| Quizzes | `GET /api/quizzes`, `POST /api/quizzes` |
| Assignments | `GET /api/assignments`, `POST /api/assignments` (JSON with `file_base64`), `GET /api/assignments/:id/file` |
| Admin assignments | `GET /api/admin/assignments`, `POST /api/admin/assignments/:id/grade` |
| Timetable | `GET /api/sessions`, `POST /api/admin/sessions`, `POST /api/admin/sessions/bulk`, `DELETE /api/admin/sessions/:id` |
| Attendance | `GET /api/admin/sessions/:id/attendance`, `POST /api/admin/sessions/:id/attendance` |
| Announcements | `GET /api/announcements`, `POST /api/announcements`, `DELETE /api/announcements/:id` |
| Certificates | `GET /api/certificate`, `POST /api/certificate/claim`, `POST /api/admin/users/:id/certificate` |
| Admin users | `GET /api/admin/users`, `POST /api/admin/users`, `POST /api/admin/users/:id/reset`, `DELETE /api/admin/users/:id` |
| Health | `GET /healthz` |

---

## 9. Known limits and next steps

- **Database:** PostgreSQL (Supabase) is the only database. `DATABASE_URL` is required. The layer in `db.py`
  translates the few older SQL constructs the application uses.
- **Login rate limiting** is not built in. Protect `/api/login` at the reverse-proxy level (for example
  with Caddy's rate-limit plugin, or by fail2ban on repeated 401 responses) before launch.
- **File uploads** are sent as base64 inside JSON, which keeps the server dependency-free. The 8 MB limit
  is enforced by the server, and the upload type is checked against an allow-list.
- **Passwords** are hashed with PBKDF2-SHA256 (200,000 rounds) and a per-user random salt.
- **Sessions** last seven days. Changing a password, or an admin resetting one, signs the account out elsewhere.
- **Single-process server:** the built-in server is designed for this scale. For very large cohorts, run it
  behind Caddy as configured, and consider a more capable WSGI server.
