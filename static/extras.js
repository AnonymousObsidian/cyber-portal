"use strict";
/* VigilCore extensions, loaded after app.js: CTF Arena, badges, live updates, hackathons and CTFs,
   certificate sharing, public verification, and admin tools for events and news. */

Object.assign(T, {
  nav_ctf: ["CTF Arena", "CTF ارینا"],
  nav_badges: ["Badges", "بیجز"],
  nav_updates: ["Live Updates", "لائیو اپڈیٹس"],
  k_hands: ["Hands-on", "عملی"],
  ctf_title: ["CTF Arena", "CTF ارینا"],
  ctf_sub: ["Real-world style challenges: decode data, read logs, check email headers, spot misconfigurations. Find the flag, submit it and earn points.",
    "حقیقی دنیا جیسے چیلنجز: ڈیٹا ڈی کوڈ کریں، لاگز پڑھیں، ای میل ہیڈرز چیک کریں، غلط ترتیبات تلاش کریں۔ فلیگ ڈھونڈ کر جمع کریں اور پوائنٹس حاصل کریں۔"],
  ctf_lang_note: ["CTF challenge text is shown in English.", "چیلنج کا متن انگریزی میں ہے۔"],
  your_points: ["Your points", "آپ کے پوائنٹس"],
  flags_captured: ["flags captured", "فلیگ حاصل"],
  submit_flag: ["Submit flag", "فلیگ جمع کریں"],
  hint: ["Hint", "اشارہ"],
  solved: ["solved", "حل شدہ"],
  already_solved: ["Already solved", "پہلے ہی حل ہو چکا"],
  flag_correct: ["Correct! +{p} points", "درست! +{p} پوائنٹس"],
  flag_wrong: ["Not the flag. Keep going.", "یہ فلیگ نہیں۔ کوشش جاری رکھیں۔"],
  solves_n: ["{n} solved this", "{n} نے حل کیا"],
  leaderboard: ["Leaderboard", "لیڈر بورڈ"],
  rank_points: ["{p} pts · {s} solved", "{p} پوائنٹس · {s} حل"],
  platforms_title: ["Real-world CTF platforms", "حقیقی دنیا کے CTF پلیٹ فارمز"],
  platforms_sub: ["Practise on established platforms. Many are free to start.",
    "مستند پلیٹ فارمز پر مشق کریں۔ ان میں سے بہت سے شروع کرنے کے لیے مفت ہیں۔"],
  badges_title: ["Badges", "بیجز"],
  badges_sub: ["Complete a week to earn its badge. Modules, tracks, your certificate and CTF milestones earn more.",
    "ہفتہ مکمل کریں تو اس کا بیج ملے گا۔ ماڈیولز، ٹریکس، سرٹیفکیٹ اور CTF سنگ میل مزید بیج دیتے ہیں۔"],
  badges_count: ["{e} of {t} earned", "{t} میں سے {e} حاصل"],
  badge_week: ["Week {n}", "ہفتہ {n}"],
  badge_module: ["Module {n}", "ماڈیول {n}"],
  badge_track: ["{track} track", "{track} ٹریک"],
  badge_cert: ["Certified", "سند یافتہ"],
  badge_cert_desc: ["Certificate issued", "سرٹیفکیٹ جاری"],
  badge_ctf1: ["First flag", "پہلا فلیگ"],
  badge_ctf5: ["Five flags", "پانچ فلیگ"],
  badge_ctfall: ["Flag master", "فلیگ ماسٹر"],
  badge_unlocked: ["Badge unlocked: {name}", "بیج حاصل: {name}"],
  badge_sec_week: ["Weekly badges", "ہفتہ وار بیج"],
  badge_sec_module: ["Module badges", "ماڈیول بیج"],
  badge_sec_track: ["Track badges", "ٹریک بیج"],
  badge_sec_milestone: ["Milestones", "سنگ میل"],
  earned: ["Earned", "حاصل"],
  locked: ["Locked", "مقفل"],
  k_updates: ["Live", "لائیو"],
  live: ["LIVE", "لائیو"],
  updates_title: ["Live Updates", "لائیو اپڈیٹس"],
  updates_sub: ["World cyber news from official feeds, plus hackathons and CTFs you can join.",
    "سرکاری فیڈز سے عالمی سائبر خبریں، اور وہ ہیکاتھونز اور CTFs جن میں آپ شامل ہو سکتے ہیں۔"],
  tab_world: ["World news", "عالمی خبریں"],
  tab_events: ["Hackathons & CTFs", "ہیکاتھون اور CTF"],
  last_updated: ["Last updated: {t}", "آخری اپ ڈیٹ: {t}"],
  never_updated: ["Not refreshed yet", "ابھی تازہ نہیں ہوا"],
  feeds_ok: ["{o} of {t} feeds reachable", "{t} میں سے {o} فیڈز دستیاب"],
  no_news: ["No updates yet. If this server cannot reach the feeds, an admin can check them below.",
    "ابھی کوئی اپڈیٹ نہیں۔ اگر یہ سرور فیڈز تک نہیں پہنچ سکتا تو ایڈمن نیچے سے چیک کر سکتا ہے۔"],
  refresh_now: ["Refresh now", "ابھی تازہ کریں"],
  read_more: ["Read ↗", "پڑھیں ↗"],
  register_event: ["Details and registration ↗", "تفصیل اور رجسٹریشن ↗"],
  ev_hackathon: ["Hackathon", "ہیکاتھون"],
  ev_ctf: ["CTF", "CTF"],
  starts: ["Starts", "آغاز"],
  ends: ["Ends", "اختتام"],
  no_events: ["No events listed yet.", "ابھی کوئی ایونٹ درج نہیں۔"],
  event_admin: ["Hackathons & CTFs (admin)", "ہیکاتھون اور CTF (ایڈمن)"],
  event_kind: ["Type", "قسم"],
  organiser: ["Organiser", "منتظم"],
  starts_on: ["Starts on", "آغاز کی تاریخ"],
  ends_on: ["Ends on", "اختتام کی تاریخ"],
  add_event: ["Add event", "ایونٹ شامل کریں"],
  event_added: ["Event added", "ایونٹ شامل ہو گیا"],
  event_removed: ["Event removed", "ایونٹ ہٹا دیا گیا"],
  feeds_refreshed: ["Feeds refreshed", "فیڈز تازہ ہو گئیں"],
  news_admin: ["News feeds", "نیوز فیڈز"],
  share_title: ["Share your achievement", "اپنی کامیابی شیئر کریں"],
  share_sub: ["Post to LinkedIn, X, Facebook or WhatsApp. Your verification link lets anyone check the certificate.",
    "LinkedIn، X، Facebook یا WhatsApp پر پوسٹ کریں۔ تصدیقی لنک سے کوئی بھی سرٹیفکیٹ چیک کر سکتا ہے۔"],
  share_linkedin: ["Add to LinkedIn", "LinkedIn میں شامل کریں"],
  share_x: ["Post on X", "X پر پوسٹ کریں"],
  share_facebook: ["Share on Facebook", "Facebook پر شیئر کریں"],
  share_whatsapp: ["Share on WhatsApp", "WhatsApp پر شیئر کریں"],
  copy_link: ["Copy verification link", "تصدیقی لنک کاپی کریں"],
  copied: ["Link copied", "لنک کاپی ہو گیا"],
  share_note: ["Platforms without link sharing (such as Instagram) need the certificate PDF or image uploaded directly. Use Print or save as PDF first.",
    "جن پلیٹ فارمز پر لنک شیئرنگ نہیں (جیسے Instagram)، وہاں سرٹیفکیٹ کی PDF یا تصویر براہ راست اپلوڈ کریں۔ پہلے پرنٹ یا PDF محفوظ کریں۔"],
  verified: ["Verified credential", "تصدیق شدہ سند"],
  not_verified: ["Certificate not found", "سرٹیفکیٹ نہیں ملا"],
  not_verified_text: ["This code does not match any certificate issued by VigilCore Academy.",
    "یہ کوڈ VigilCore Academy کے جاری کردہ کسی سرٹیفکیٹ سے میل نہیں کھاتا۔"],
  verified_text: ["{name} completed the Professional Cyber Security Programme at VigilCore Academy.",
    "{name} نے VigilCore Academy سے پروفیشنل سائبر سیکیورٹی پروگرام مکمل کیا۔"],
  issued_on: ["Issued on {d}", "{d} کو جاری"],
  cert_no: ["Certificate No.", "سرٹیفکیٹ نمبر"],
  verify_again: ["Check another code", "کوئی اور کوڈ چیک کریں"],
  learn_more: ["Learn more at VigilCore Academy", "VigilCore Academy پر مزید جانیں"],
  k_achievements: ["Achievements", "کامیابیاں"],
  video_bulk: ["Video links for every lesson", "ہر سبق کے ویڈیو لنکس"],
  video_bulk_help: ["Find each lesson's video with the search button, open the video, copy its link and paste it below. One video per week; a new line replaces that week's video. Links that are search pages are rejected.",
    "ہر سبق کی ویڈیو تلاش کرنے کے لیے سرچ بٹن استعمال کریں، ویڈیو کھولیں، اس کا لنک کاپی کر کے نیچے پیسٹ کریں۔ ہر ہفتے کے لیے ایک ویڈیو؛ نئی لائن اس ہفتے کی ویڈیو کی جگہ لیتی ہے۔ سرچ صفحات کے لنک قبول نہیں۔"],
  video_cover: ["{n} of 26 weeks have a video", "26 میں سے {n} ہفتوں کی ویڈیو موجود"],
  video_lines: ["One line per week: week | link | title (optional)", "ہر ہفتے کے لیے ایک لائن: ہفتہ | لنک | عنوان (اختیاری)"],
  video_save: ["Save video links", "ویڈیو لنکس محفوظ کریں"],
  video_find: ["Find video ↗", "ویڈیو تلاش ↗"],
  video_linked: ["linked", "لنک شامل"],
  video_missing: ["missing", "باقی"],
  video_saved: ["{n} video links saved", "{n} ویڈیو لنکس محفوظ"],
  max_points: ["Max points", "کل ممکنہ پوائنٹس"],
});


/* ---------------------------------------------------------- CTF Arena */

/* ------------------------------------------------------ live refresh */

// Background refresh for the parts of a page that change on their own (scoreboards, feeds).
// Only the live fragment is redrawn, so typing in a flag box or a form is never lost.
let LIVE_TIMER = null;
function startLive(ms, tick) {
  stopLive();
  LIVE_TIMER = setInterval(async () => {
    if (document.hidden) return;
    try { await tick(); } catch (_) { /* offline or logged out: try again next tick */ }
  }, ms);
}
function stopLive() {
  if (LIVE_TIMER) { clearInterval(LIVE_TIMER); LIVE_TIMER = null; }
}
window.addEventListener("hashchange", stopLive);
const liveBadge = () => `<span class="live-badge"><i></i>${t("live")}</span>`;

const DIFF_CLASS = { easy: "ok", medium: "warn", hard: "bad" };

function ctfCard(ch) {
  return `
    <article id="ch-${ch.id}" class="card ctf-card ${ch.solved ? "done" : ""}">
      <div class="row">
        ${chip(ch.difficulty, DIFF_CLASS[ch.difficulty] || "info")} ${chip(ch.category)}
        ${chip(`${ch.points} pts`, "warn")} ${ch.solved ? chip(t("solved"), "ok") : ""}
      </div>
      <h3>${esc(ch.title)}</h3>
      <p>${esc(ch.scenario)}</p>
      <pre class="notes">${esc(ch.artifact)}</pre>
      <details><summary>${t("hint")}</summary><p>${esc(ch.hint)}</p></details>
      <form data-form="flag" data-id="${ch.id}" class="inline ctf-form">
        <input name="flag" placeholder="VC{...}" autocomplete="off" maxlength="200" required>
        <button class="btn small" type="submit">${t("submit_flag")}</button>
      </form>
      <small class="muted" data-solves="${ch.id}">${t("solves_n", { n: ch.solves })}</small>
    </article>`;
}

function ctfLiveBoard(d, lb) {
  const solved = d.challenges.filter((c) => c.solved).length;
  return `
    <div class="grid4">
      ${stat(d.points, t("your_points"))}
      ${stat(`${solved}/${d.challenges.length}`, t("flags_captured"))}
      ${stat(d.total_points, t("max_points"))}
      ${stat(lb.leaders.length ? lb.leaders[0].name : "—", t("leaderboard"))}
    </div>
    <section class="card"><h2>${t("leaderboard")} ${liveBadge()}</h2>
      ${lb.leaders.length ? `<ol class="leaders">${lb.leaders.map((x) =>
        `<li><b>${esc(x.name)}</b> <small class="muted">${t("rank_points", { p: x.points, s: x.solves })}</small></li>`).join("")}</ol>`
        : `<p class="muted">—</p>`}
    </section>`;
}

async function ctfPage() {
  const [d, lb] = await Promise.all([api("GET", "/api/ctf"), api("GET", "/api/ctf/leaderboard")]);
  startLive(15000, async () => {
    const [d2, lb2] = await Promise.all([api("GET", "/api/ctf"), api("GET", "/api/ctf/leaderboard")]);
    const box = document.getElementById("ctf-live");
    if (box) box.innerHTML = ctfLiveBoard(d2, lb2);
    const grid = document.querySelector(".ctf-grid");
    d2.challenges.forEach((c) => {
      if (grid && !document.getElementById(`ch-${c.id}`)) {
        grid.insertAdjacentHTML("beforeend", ctfCard(c));
        toast(t("ctf_new_toast"));
      }
      document.querySelectorAll(`[data-solves="${c.id}"]`).forEach((el) => { el.textContent = t("solves_n", { n: c.solves }); });
    });
  });
  return `
    <header class="pagehead"><span class="kicker">${t("k_hands")}</span><h1>${t("ctf_title")}</h1>
      <p class="muted">${t("ctf_sub")}</p>
      ${LANG === "ur" ? `<p class="muted tiny">${t("ctf_lang_note")}</p>` : ""}</header>
    <div id="ctf-live">${ctfLiveBoard(d, lb)}</div>
    <div class="ctf-grid">${d.challenges.map(ctfCard).join("")}</div>
    <section class="card"><h2>${t("platforms_title")}</h2><p class="muted">${t("platforms_sub")}</p>
      <ul class="linklist">${d.platforms.map((p) => `<li><a href="${safeUrl(p.url)}" target="_blank" rel="noopener noreferrer">${esc(p.name)} ↗</a><small class="muted">${esc(p.note)}</small></li>`).join("")}</ul>
    </section>`;
}

forms.flag = async (f) => {
  const before = (await badgeIds()).set;
  const r = await api("POST", `/api/ctf/${f.dataset.id}/submit`, { flag: v(f, "flag") });
  if (r.correct) {
    toast(r.already_solved ? t("already_solved") : t("flag_correct", { p: r.points_awarded }));
    if (!r.already_solved) await announceNewBadges(before);
    route();
  } else {
    toast(t("flag_wrong"), false);
  }
};

/* ------------------------------------------------------------ badges */

async function badgeIds() {
  try {
    const d = await api("GET", "/api/badges");
    return { set: new Set(d.badges.filter((b) => b.earned).map((b) => b.id)), data: d };
  } catch (_) {
    return { set: new Set(), data: null };
  }
}

function badgeName(id, c) {
  const [kind, key] = id.split("-");
  if (kind === "week") return t("badge_week", { n: key });
  if (kind === "module") return t("badge_module", { n: key });
  if (kind === "track") {
    const tr = c && c.tracks.find((x) => x.key === id.slice(6));
    return t("badge_track", { track: tr ? ct(tr, "title") : id });
  }
  if (id === "cert") return t("badge_cert");
  if (id === "ctf-1") return t("badge_ctf1");
  if (id === "ctf-5") return t("badge_ctf5");
  if (id === "ctf-all") return t("badge_ctfall");
  return id;
}

// Compares badges before and after an action, and shows a toast for each new one.
async function announceNewBadges(before) {
  const after = await badgeIds();
  const c = S.content;
  after.set.forEach((id) => {
    if (!before || !before.has(id)) toast(t("badge_unlocked", { name: badgeName(id, c) }));
  });
  return after;
}

const baseToggle = actions.toggle;
actions.toggle = async (el) => {
  const before = (await badgeIds()).set;
  await baseToggle(el);
  await announceNewBadges(before);
};

function medalIcon(b) {
  if (b.kind === "week") return `W${b.n}`;
  if (b.kind === "module") return `M${b.n}`;
  if (b.kind === "track") return "TR";
  if (b.kind === "cert") return "★";
  return b.n === 0 ? "CTF" : `${b.n}F`;
}

async function badgesPage() {
  const [d, c] = await Promise.all([api("GET", "/api/badges"), loadContent()]);
  const card = (b) => {
    const title = badgeName(b.id, c);
    let desc = "";
    if (b.kind === "week") desc = ct(c.lessons.find((l) => l.week === b.n) || {}, "title") || "";
    if (b.kind === "module") desc = ct(c.modules.find((m) => m.key === `m${b.n}`) || {}, "title") || "";
    if (b.kind === "cert") desc = t("badge_cert_desc");
    if (b.kind === "ctf") desc = t("ctf_title");
    if (b.kind === "track") desc = t("tracks_title");
    const tier = b.kind === "week" ? "blue" : b.kind === "module" ? "red" : b.kind === "track" ? "amber" : "gold";
    return `<div class="badge ${b.earned ? "earned" : "locked"} tier-${tier}">
      <span class="medal">${esc(medalIcon(b))}</span>
      <b>${esc(title)}</b><small>${esc(desc)}</small>
      <em>${b.earned ? t("earned") : t("locked")}</em>
      ${b.earned && b.token ? `<div class="badge-actions">
        <button class="btn small blue" data-action="share-badge" data-name="${esc(title)}" data-token="${esc(b.token)}">${t("badge_share")}</button>
        <button class="btn small" data-action="download-badge" data-token="${esc(b.token)}" data-title="${esc(title)}" data-icon="${esc(medalIcon(b))}" data-tier="${tier}">${t("download_png")}</button>
      </div>` : ""}
    </div>`;
  };
  const section = (heading, list) => `<h3 class="level-head">${heading}</h3><div class="badge-grid">${list.map(card).join("")}</div>`;
  const weeks = d.badges.filter((b) => b.kind === "week");
  const modules = d.badges.filter((b) => b.kind === "module");
  const tracksB = d.badges.filter((b) => b.kind === "track");
  const milestones = d.badges.filter((b) => b.kind === "cert" || b.kind === "ctf");
  return `
    <header class="pagehead"><span class="kicker">${t("k_achievements")}</span><h1>${t("badges_title")}</h1>
      <p class="muted">${t("badges_sub")}</p></header>
    <div class="grid4">${stat(t("badges_count", { e: d.earned, t: d.total }), t("badges_title"))}</div>
    <div id="badge-share"></div>
    ${section(t("badge_sec_week"), weeks)}
    ${section(t("badge_sec_module"), modules)}
    ${section(t("badge_sec_track"), tracksB)}
    ${section(t("badge_sec_milestone"), milestones)}`;
}

/* -------------------------------------------------------- live updates */

let NEWS_FILTER = "all";
const NEWS_CATS = ["all", "attacks", "vulnerabilities", "ai", "policy", "general"];

function newsBlock(items, status) {
  const okCount = status.feeds.filter((f) => f.ok).length;
  const when = status.last_refresh ? t("last_updated", { t: esc(status.last_refresh) }) : t("never_updated");
  const shown = items.filter((n) => NEWS_FILTER === "all" || (n.category || "general") === NEWS_FILTER);
  return `
    <section class="card"><div class="row" style="justify-content:space-between">
      <div><b>${when}</b>${status.feeds.length ? ` <small class="muted">· ${t("feeds_ok", { o: okCount, t: status.feeds.length })}</small>` : ""}</div>
      <div class="row">${liveBadge()}${S.me && S.me.role === "admin" ? `<button class="btn small blue" data-action="refresh-news">${t("refresh_now")}</button>` : ""}</div>
    </div>
    <div class="news-filters">${NEWS_CATS.map((c) => `<button class="news-chip ${NEWS_FILTER === c ? "on" : ""}" data-action="news-filter" data-cat="${c}">${t("news_cat_" + c)}</button>`).join("")}</div>
    </section>
    ${shown.length ? `<div class="news-list">${shown.map((n) => `
      <article class="card news" data-cat="${esc(n.category || "general")}">
        <div class="row"><span class="kicker">${esc(n.source)}</span>${chip(t("news_cat_" + (n.category || "general")), "info")}<small class="muted">${esc(n.published)}</small></div>
        <h3>${esc(n.title)}</h3>
        ${n.link && /^https?:/.test(n.link) ? `<a href="${safeUrl(n.link)}" target="_blank" rel="noopener noreferrer">${t("read_more")}</a>` : ""}
      </article>`).join("")}</div>` : `<section class="card"><p class="muted">${t("no_news")}</p></section>`}`;
}

actions["news-filter"] = async (el) => {
  NEWS_FILTER = el.dataset.cat;
  route();
};

async function updatesPage(arg) {
  const tab = arg === "events" ? "events" : "world";
  const tabs = `<nav class="track-tabs">
    <a href="#/updates/world" class="${tab === "world" ? "on" : ""}">${t("tab_world")}</a>
    <a href="#/updates/events" class="${tab === "events" ? "on" : ""}">${t("tab_events")}</a></nav>`;
  const header = `<header class="pagehead"><span class="kicker">${t("k_updates")}</span>
    <h1>${t("updates_title")}</h1><p class="muted">${t("updates_sub")}</p></header>`;
  if (tab === "events") {
    const { events } = await api("GET", "/api/events");
    return header + tabs + `<div class="grid2">${events.map((e) => `
      <article class="card event">
        <div class="row">${chip(e.kind === "ctf" ? t("ev_ctf") : t("ev_hackathon"), e.kind === "ctf" ? "bad" : "info")}
          ${e.starts_on ? chip(`${t("starts")}: ${e.starts_on}`, "warn") : ""}
          ${e.ends_on && e.ends_on !== e.starts_on ? chip(`${t("ends")}: ${e.ends_on}`, "warn") : ""}</div>
        <h3>${esc(e.title)}</h3>
        <p class="muted">${esc(e.organiser)}${e.organiser && e.location ? " · " : ""}${esc(e.location)}</p>
        <p>${esc(e.note)}</p>
        ${e.url ? `<a class="btn small blue" href="${safeUrl(e.url)}" target="_blank" rel="noopener noreferrer">${t("register_event")}</a>` : ""}
      </article>`).join("") || `<p class="muted">${t("no_events")}</p>`}</div>`;
  }
  const { items, status } = await api("GET", "/api/news");
  startLive(60000, async () => {
    const r = await api("GET", "/api/news");
    const box = document.getElementById("news-live");
    if (box) box.innerHTML = newsBlock(r.items, r.status);
  });
  return header + tabs + `<div id="news-live">${newsBlock(items, status)}</div>`;
}

actions["refresh-news"] = async () => {
  await api("POST", "/api/admin/news/refresh");
  toast(t("feeds_refreshed"));
  route();
};

actions["del-event"] = async (el) => {
  if (!confirm(t("confirm_lib"))) return;
  await api("DELETE", `/api/admin/events/${el.dataset.id}`);
  toast(t("event_removed"));
  route();
};

forms.event = async (f) => {
  await api("POST", "/api/admin/events", {
    kind: f.elements.kind.value,
    title: v(f, "title"),
    organiser: v(f, "organiser"),
    starts_on: f.elements.starts_on.value || null,
    ends_on: f.elements.ends_on.value || null,
    location: v(f, "location"),
    url: v(f, "url"),
    note: v(f, "note"),
  });
  toast(t("event_added"));
  route();
};

/* ------------------------------------------- certificate sharing & verify */

function shareBlock(cert) {
  const url = `${location.origin}/#/verify/${cert.code}`;
  const issued = new Date(String(cert.issued_at).replace(" ", "T") + "Z");
  const year = isNaN(issued) ? new Date().getFullYear() : issued.getUTCFullYear();
  const month = isNaN(issued) ? new Date().getMonth() + 1 : issued.getUTCMonth() + 1;
  const enc = encodeURIComponent;
  const text = LANG === "ur"
    ? `میں نے VigilCore Academy سے پروفیشنل سائبر سیکیورٹی پروگرام مکمل کیا۔ تصدیق: ${url}`
    : `I completed the Professional Cyber Security Programme at VigilCore Academy. Verify it: ${url}`;
  const linkedin = `https://www.linkedin.com/profile/add?startTask=CERTIFICATION_NAME` +
    `&name=${enc("Professional Cyber Security Programme")}&organizationName=${enc("VigilCore Academy")}` +
    `&issueYear=${year}&issueMonth=${month}&certUrl=${enc(url)}&certId=${enc(cert.code)}`;
  return `
    <section class="card share no-print">
      <h2>${t("share_title")}</h2>
      <p class="muted">${t("share_sub")}</p>
      <div class="share-row">
        <a class="btn blue small" href="${linkedin}" target="_blank" rel="noopener noreferrer">${t("share_linkedin")}</a>
        <a class="btn small" href="https://twitter.com/intent/tweet?text=${enc(text)}" target="_blank" rel="noopener noreferrer">${t("share_x")}</a>
        <a class="btn small" href="https://www.facebook.com/sharer/sharer.php?u=${enc(url)}" target="_blank" rel="noopener noreferrer">${t("share_facebook")}</a>
        <a class="btn small" href="https://wa.me/?text=${enc(text)}" target="_blank" rel="noopener noreferrer">${t("share_whatsapp")}</a>
        <button class="btn small" data-action="copy-link" data-url="${esc(url)}">${t("copy_link")}</button>
      </div>
      <p class="muted tiny">${t("share_note")}</p>
    </section>`;
}

const baseCertificate = PAGES.certificate;
PAGES.certificate = async (arg, me) => {
  const html = await baseCertificate(arg, me);
  const d = await api("GET", "/api/certificate");
  return d.certificate ? html + shareBlock(d.certificate) : html;
};

actions["copy-link"] = async (el) => {
  try {
    await navigator.clipboard.writeText(el.dataset.url);
  } catch (_) {
    prompt("Copy this link:", el.dataset.url);
  }
  toast(t("copied"));
};

async function verifyView(code) {
  const shell = (inner) => `
    <div class="auth-page">
      <div class="auth-bg" aria-hidden="true"></div>
      <div class="auth-top">${langSwitch()}</div>
      <section class="auth-card verify-card">${brandHtml()}${inner}</section>
      ${footer()}
    </div>`;
  const form = `
    <form data-form="verify" class="auth-form">
      <label><span>${t("cert_code")}</span><input name="code" required maxlength="13" pattern="PCSP-[0-9A-Fa-f]{8}" placeholder="PCSP-XXXXXXXX" autocomplete="off"></label>
      <button class="btn" type="submit">${t("verify_btn")}</button>
    </form>`;
  if (!code) {
    app.innerHTML = shell(`<span class="kicker">${t("verify_portal")}</span><h1>${t("verify_portal_title")}</h1>
      <p>${t("verify_portal_text")}</p>${form}
      <p class="row" style="justify-content:center;margin-top:1rem"><a href="#/login">${t("learn_more")}</a></p>`);
    return;
  }
  try {
    const r = await api("GET", `/api/verify/${encodeURIComponent(code)}`);
    const sig = r.signatory || {};
    const title = r.type === "track" ? r.track_title : t("programme_title");
    app.innerHTML = shell(`
      <span class="kicker">${t("verified")}</span>
      <h1 class="verify-ok">${esc(r.name)}</h1>
      <p><b>${esc(title)}</b></p>
      <p>${r.type === "track" ? t("verified_track_text", { name: esc(r.name), track: esc(r.track_title) }) : t("verified_text", { name: esc(r.name) })}</p>
      <p class="muted">${t("issued_on", { d: esc(String(r.issued_at).slice(0, 10)) })} · ${t("cert_no")}: <b>${esc(r.code)}</b></p>
      <p class="muted">${t("issued_by", { o: esc(r.issuer || "VigilCore Academy") })}</p>
      ${sig.name ? `<div class="signatory">${signatureImg(sig)}</div>` : ""}
      <p><a href="#/verify">${t("verify_again")}</a></p>`);
  } catch (_) {
    app.innerHTML = shell(`
      <span class="kicker">${t("not_verified")}</span>
      <h1>${esc(code)}</h1><p>${t("not_verified_text")}</p>${form}`);
  }
}

forms.verify = async (f) => {
  location.hash = `#/verify/${encodeURIComponent(v(f, "code").toUpperCase())}`;
};

function signatureImg(sig) {
  return `<img class="sig-img" src="${esc(sig.signature || "/signature.png")}" alt="${esc(sig.name)} signature">
    <div class="sig-line"></div><b>${esc(sig.name)}</b>
    <span>${LANG === "ur" ? t("sig_title") : esc(sig.title)}, ${esc(sig.organisation)}</span>`;
}

/* ------------------------------------------------- admin: video links */

function coveredWeeks(resources) {
  return [...new Set(resources.filter((r) => r.kind === "video" && r.week).map((r) => r.week))].sort((a, b) => a - b);
}

// One row per week: lesson title, whether a video is linked, and a YouTube search for the admin to copy from.
function weekRows(resources, c) {
  const covered = new Set(coveredWeeks(resources));
  return c.lessons.map((l) => {
    const q = encodeURIComponent(`${l.title} cybersecurity tutorial`);
    return `<div class="vweek ${covered.has(l.week) ? "ok" : "bad"}">
      <b>W${l.week}</b> <span>${esc(ct(l, "title"))}</span>
      <a class="btn small blue" target="_blank" rel="noopener noreferrer"
         href="https://www.youtube.com/results?search_query=${q}">${t("video_find")}</a>
      <small>${covered.has(l.week) ? t("video_linked") : t("video_missing")}</small></div>`;
  }).join("");
}

forms["videos-bulk"] = async (f) => {
  const lines = f.elements.lines.value.split("\n").map((x) => x.trim()).filter(Boolean);
  const r = await api("POST", "/api/admin/videos/bulk", { lines });
  const bad = r.results.filter((x) => !x.ok);
  toast(bad.length ? `${r.saved} saved · ${bad.length} need fixing: ${bad[0].error}` : t("video_saved", { n: r.saved }), !bad.length);
  route();
};

/* -------------------------------------------- admin: events and feeds */

const baseAdmin = PAGES.admin;
PAGES.admin = async (arg, me) => {
  const html = await baseAdmin(arg, me);
  const { events } = await api("GET", "/api/events");
  const { resources } = await api("GET", "/api/resources");
  const c = await loadContent();
  return html + `
    <section class="card"><h2>${t("event_admin")}</h2>
      <form data-form="event" class="stack">
        <div class="inline">
          <label>${t("event_kind")} <select name="kind"><option value="ctf">CTF</option><option value="hackathon">${t("ev_hackathon")}</option></select></label>
          <label>${t("starts_on")} <input type="date" name="starts_on"></label>
          <label>${t("ends_on")} <input type="date" name="ends_on"></label>
        </div>
        <label>${t("title")} <input name="title" required minlength="3" maxlength="120"></label>
        <label>${t("organiser")} <input name="organiser" maxlength="120"></label>
        <label>${t("location")} <input name="location" maxlength="120"></label>
        <label>${t("link_label")} <input name="url" maxlength="500" placeholder="https://..."></label>
        <label>${t("notes_label")} <input name="note" maxlength="500"></label>
        <div><button class="btn" type="submit">${t("add_event")}</button></div>
      </form>
      <div class="scroll" style="margin-top:1rem"><table class="table"><thead><tr><th>${t("event_kind")}</th><th>${t("title")}</th><th>${t("starts_on")}</th><th></th></tr></thead>
        <tbody>${events.map((e) => `<tr><td>${esc(e.kind)}</td><td>${esc(e.title)}</td><td>${esc(e.starts_on || "—")}</td>
          <td class="actions"><button class="btn small danger" data-action="del-event" data-id="${e.id}">${t("delete")}</button></td></tr>`).join("")}</tbody>
      </table></div>
    </section>
    <section class="card"><h2>${t("video_bulk")}</h2>
      <p class="muted">${t("video_bulk_help")}</p>
      <div class="row" style="margin-bottom:.6rem"><span class="kicker">${t("video_cover", { n: coveredWeeks(resources).length })}</span></div>
      <div class="video-admin-grid">${weekRows(resources, c)}</div>
      <form data-form="videos-bulk" class="stack" style="margin-top:1rem">
        <label>${t("video_lines")} <textarea name="lines" rows="6" placeholder="4 | https://youtu.be/XXXXXXXXXXX | Subnetting walkthrough"></textarea></label>
        <div><button class="btn" type="submit">${t("video_save")}</button></div>
      </form>
    </section>
    <section class="card"><h2>${t("news_admin")}</h2>
      <button class="btn small blue" data-action="refresh-news">${t("refresh_now")}</button>
    </section>`;
};

/* ------------------------------------------------------- navigation */

NAV.splice(NAV.findIndex(([key]) => key === "library") + 1, 0,
  ["ctf", "nav_ctf"], ["badges", "nav_badges"], ["updates", "nav_updates"]);
PAGES.ctf = ctfPage;
PAGES.badges = badgesPage;
PAGES.updates = updatesPage;

/* ======================================================= round 4 features */

Object.assign(T, {
  category: ["Category", "زمرہ"],
  difficulty: ["Difficulty", "مشکل"],
  points: ["Points", "پوائنٹس"],
  course: ["Course", "کورس"],
  summary: ["Summary", "خلاصہ"],
  hands_on_label: ["Hands-on task", "عملی کام"],
  scenario_label: ["Scenario (what the student sees)", "صورتحال (طالب علم کیا دیکھتا ہے)"],
  artifact_label: ["Artifact (log, header, config or data)", "آرٹیفیکٹ (لاگ، ہیڈر، کنفیگ یا ڈیٹا)"],
});
Object.assign(T, {
  content_editor: ["Content editor", "مواد کا ایڈیٹر"],
  content_editor_help: ["Edit any lesson or course line by line, and add CTF challenges. Students see changes straight away.",
    "کسی بھی سبق یا کورس کو سطر وار ترمیم کریں، اور CTF چیلنج شامل کریں۔ طلبہ تبدیلیاں فوراً دیکھیں گے۔"],
  lesson_edit: ["Edit a lesson", "سبق میں ترمیم"],
  course_edit: ["Edit a course", "کورس میں ترمیم"],
  topics_lines: ["Topics (one per line)", "نکات (ہر لائن میں ایک)"],
  lab_task: ["Lab task", "عملی کام"],
  evidence_label: ["Evidence to submit", "جمع کرانے کے شواہد"],
  save_changes: ["Save changes", "تبدیلیاں محفوظ کریں"],
  content_saved: ["Saved. Students see it now.", "محفوظ ہو گیا۔ طلبہ اب دیکھ سکتے ہیں۔"],
  ctf_add: ["Add a CTF challenge", "CTF چیلنج شامل کریں"],
  ctf_flag: ["Flag (stored as a hash)", "فلیگ (ہیش کے طور پر محفوظ)"],
  ctf_saved: ["Challenge published", "چیلنج شائع ہو گیا"],
  ctf_new_toast: ["New CTF challenge available", "نیا CTF چیلنج دستیاب"],
  ctf_list: ["Challenges", "چیلنجز"],
  transcript_title: ["Course transcript", "کورس ٹرانسکرپٹ"],
  transcript_done: ["{n} of {t} courses complete", "{t} میں سے {n} کورسز مکمل"],
  track_certs: ["Track certificates", "ٹریک سرٹیفکیٹس"],
  track_cert_desc: ["Issued automatically when every course in a track is complete.", "ٹریک کے تمام کورسز مکمل ہونے پر خودکار جاری ہوتا ہے۔"],
  completed_courses: ["Completed courses", "مکمل شدہ کورسز"],
  track_completed: ["Completed tracks: {list}", "مکمل ٹریکس: {list}"],
  verify_link: ["Verify ↗", "تصدیق ↗"],
  verified_track_text: ["{name} completed the {track} track at VigilCore Academy.", "{name} نے VigilCore Academy میں {track} ٹریک مکمل کیا۔"],
  track_share_text: ["I completed the {track} track at VigilCore Academy. Verify it: {url}", "میں نے VigilCore Academy میں {track} ٹریک مکمل کیا۔ تصدیق: {url}"],
  badge_share: ["Share badge", "بیج شیئر کریں"],
  badge_share_text: ['I earned the "{name}" badge at VigilCore Academy.', 'میں نے VigilCore Academy سے "{name}" بیج حاصل کیا۔'],
  share_badge_title: ["Share this badge", "یہ بیج شیئر کریں"],
  share_linkedin_post: ["Share on LinkedIn", "LinkedIn پر شیئر کریں"],
});

// One set of share buttons for any text and link.
function shareRow(text, url) {
  const enc = encodeURIComponent;
  return `<div class="share-row">
    <a class="btn small blue" target="_blank" rel="noopener noreferrer" href="https://www.linkedin.com/sharing/share-offsite/?url=${enc(url)}">${t("share_linkedin_post")}</a>
    <a class="btn small" target="_blank" rel="noopener noreferrer" href="https://twitter.com/intent/tweet?text=${enc(text)}">${t("share_x")}</a>
    <a class="btn small" target="_blank" rel="noopener noreferrer" href="https://www.facebook.com/sharer/sharer.php?u=${enc(url)}">${t("share_facebook")}</a>
    <a class="btn small" target="_blank" rel="noopener noreferrer" href="https://wa.me/?text=${enc(text)}">${t("share_whatsapp")}</a>
    <button class="btn small" data-action="copy-link" data-url="${esc(url)}">${t("copy_link")}</button>
  </div>`;
}

actions["share-badge"] = (el) => {
  const box = document.getElementById("badge-share");
  if (!box) return;
  const name = el.dataset.name;
  box.innerHTML = `<section class="card share"><h2>${t("share_badge_title")}</h2>
    <p><b>${esc(name)}</b></p>${shareRow(t("badge_share_text", { name }), location.origin + "/")}</section>`;
  box.scrollIntoView({ behavior: "smooth", block: "center" });
};

function transcriptBlock(d, c) {
  const trackTitle = (key) => {
    const tr = c.tracks.find((x) => x.key === key);
    return tr ? ct(tr, "title") : key;
  };
  const pct = d.transcript.total ? Math.round(d.transcript.completed.length / d.transcript.total * 100) : 0;
  return `
    <section class="card transcript no-print">
      <h2>${t("transcript_title")}</h2>
      <p class="muted">${t("transcript_done", { n: d.transcript.completed.length, t: d.transcript.total })}</p>
      <div class="progress"><div style="width:${pct}%"></div></div>
      <h3 style="margin-top:1rem">${t("track_certs")}</h3>
      <p class="muted">${t("track_cert_desc")}</p>
      ${d.track_certificates.length ? d.track_certificates.map((tc) => {
        const url = `${location.origin}/#/verify/${tc.code}`;
        return `<div class="track-cert">
          <b>${esc(trackTitle(tc.track))}</b> ${chip(tc.code, "ok")}
          <a href="#/verify/${esc(tc.code)}">${t("verify_link")}</a>
          ${shareRow(t("track_share_text", { track: trackTitle(tc.track), url }), url)}
        </div>`;
      }).join("") : `<p class="muted">—</p>`}
      <h3 style="margin-top:1rem">${t("completed_courses")}</h3>
      <ul>${d.transcript.completed.map((item) => {
        const course = c.courses.find((x) => x.key === item.key);
        return `<li>${esc(course ? ct(course, "title") : item.title)} <small class="muted">${esc(trackTitle(item.track))}</small></li>`;
      }).join("") || "<li class=\"muted\">—</li>"}</ul>
    </section>`;
}

const certBeforeTranscript = PAGES.certificate;
PAGES.certificate = async (arg, me) => {
  let html = await certBeforeTranscript(arg, me);
  const [d, c] = await Promise.all([api("GET", "/api/certificate"), loadContent()]);
  if (d.certificate && d.track_certificates.length) {
    const names = d.track_certificates.map((x) => {
      const tr = c.tracks.find((y) => y.key === x.track);
      return esc(tr ? ct(tr, "title") : x.track);
    }).join(", ");
    html = html.replace("</article>", `<p>${t("track_completed", { list: names })}</p></article>`);
  }
  return html + transcriptBlock(d, c);
};

async function contentEditorBlock() {
  const [c, ctf] = await Promise.all([loadContent(), api("GET", "/api/ctf")]);
  const first = c.lessons[0];
  const lessonOpts = c.lessons.map((l) => `<option value="${l.week}" data-title="${esc(l.title)}"
      data-topics="${esc(l.topics.join("\n"))}" data-lab="${esc(l.lab_task)}" data-ev="${esc(l.evidence)}">W${l.week} · ${esc(l.title)}</option>`).join("");
  const courseOpts = c.courses.map((x) => `<option value="${x.key.slice(1)}" data-title="${esc(x.title)}"
      data-summary="${esc(x.summary)}" data-topics="${esc(x.topics.join("\n"))}" data-hands="${esc(x.hands_on)}">${esc(x.track)} · ${esc(x.title)}</option>`).join("");
  const fc = c.courses[0];
  return `
    <section class="card"><h2>${t("content_editor")}</h2><p class="muted">${t("content_editor_help")}</p>
      <h3>${t("lesson_edit")}</h3>
      <form data-form="lesson-edit" class="stack">
        <label>${t("week")} <select name="week" data-fill="lesson">${lessonOpts}</select></label>
        <label>${t("title")} <input name="title" required minlength="3" maxlength="120" value="${esc(first.title)}"></label>
        <label>${t("topics_lines")} <textarea name="topics" rows="5">${esc(first.topics.join("\n"))}</textarea></label>
        <label>${t("lab_task")} <textarea name="lab_task" rows="2">${esc(first.lab_task)}</textarea></label>
        <label>${t("evidence_label")} <textarea name="evidence" rows="2">${esc(first.evidence)}</textarea></label>
        <div><button class="btn" type="submit">${t("save_changes")}</button></div>
      </form>
      <h3 style="margin-top:1.5rem">${t("course_edit")}</h3>
      <form data-form="course-edit" class="stack">
        <label>${t("course")} <select name="course" data-fill="course">${courseOpts}</select></label>
        <label>${t("title")} <input name="title" required minlength="3" maxlength="120" value="${esc(fc.title)}"></label>
        <label>${t("summary")} <textarea name="summary" rows="2">${esc(fc.summary)}</textarea></label>
        <label>${t("topics_lines")} <textarea name="topics" rows="4">${esc(fc.topics.join("\n"))}</textarea></label>
        <label>${t("hands_on_label")} <textarea name="hands_on" rows="2">${esc(fc.hands_on)}</textarea></label>
        <div><button class="btn" type="submit">${t("save_changes")}</button></div>
      </form>
      <h3 style="margin-top:1.5rem">${t("ctf_add")}</h3>
      <form data-form="ctf-add" class="stack">
        <div class="inline">
          <label>${t("title")} <input name="title" required minlength="3" maxlength="120"></label>
          <label>${t("category")} <input name="category" required minlength="2" maxlength="40"></label>
          <label>${t("difficulty")} <select name="difficulty"><option value="easy">easy</option><option value="medium">medium</option><option value="hard">hard</option></select></label>
          <label>${t("points")} <input name="points" type="number" min="10" max="500" value="100" required></label>
        </div>
        <label>${t("scenario_label")} <textarea name="scenario" rows="2" required minlength="10" maxlength="1000"></textarea></label>
        <label>${t("artifact_label")} <textarea name="artifact" rows="4" required maxlength="4000"></textarea></label>
        <label>${t("hint")} <input name="hint" required maxlength="300"></label>
        <label>${t("ctf_flag")} <input name="flag" required minlength="3" maxlength="200" placeholder="VC{...}"></label>
        <div><button class="btn" type="submit">${t("ctf_add")}</button></div>
      </form>
      <h3 style="margin-top:1.5rem">${t("ctf_list")}</h3>
      <div class="scroll"><table class="table"><thead><tr><th>${t("category")}</th><th>${t("title")}</th><th>${t("points")}</th><th></th></tr></thead>
        <tbody>${ctf.challenges.map((x) => `<tr><td>${esc(x.category)}</td><td>${esc(x.title)}</td><td>${x.points}</td>
          <td class="actions"><button class="btn small danger" data-action="del-ctf" data-id="${x.id}">${t("delete")}</button></td></tr>`).join("")}</tbody></table></div>
    </section>`;
}

const adminBeforeEditor = PAGES.admin;
PAGES.admin = async (arg, me) => (await adminBeforeEditor(arg, me)) + (await contentEditorBlock());

document.addEventListener("change", (e) => {
  const sel = e.target;
  if (!sel.dataset || !sel.dataset.fill) return;
  const opt = sel.options[sel.selectedIndex];
  const f = sel.closest("form");
  if (sel.dataset.fill === "lesson") {
    f.elements.title.value = opt.dataset.title;
    f.elements.topics.value = opt.dataset.topics;
    f.elements.lab_task.value = opt.dataset.lab;
    f.elements.evidence.value = opt.dataset.ev;
  } else {
    f.elements.title.value = opt.dataset.title;
    f.elements.summary.value = opt.dataset.summary;
    f.elements.topics.value = opt.dataset.topics;
    f.elements.hands_on.value = opt.dataset.hands;
  }
});

const linesOf = (text) => text.split("\n").map((x) => x.trim()).filter(Boolean);

forms["lesson-edit"] = async (f) => {
  await api("PUT", `/api/admin/lessons/${f.elements.week.value}`, {
    title: v(f, "title"), topics: linesOf(f.elements.topics.value),
    lab_task: v(f, "lab_task"), evidence: v(f, "evidence") });
  S.content = null;
  toast(t("content_saved"));
  route();
};

forms["course-edit"] = async (f) => {
  await api("PUT", `/api/admin/courses/${f.elements.course.value}`, {
    title: v(f, "title"), summary: v(f, "summary"),
    topics: linesOf(f.elements.topics.value), hands_on: v(f, "hands_on") });
  S.content = null;
  toast(t("content_saved"));
  route();
};

forms["ctf-add"] = async (f) => {
  await api("POST", "/api/admin/ctf", {
    title: v(f, "title"), category: v(f, "category"), difficulty: f.elements.difficulty.value,
    points: Number(f.elements.points.value), scenario: v(f, "scenario"),
    artifact: f.elements.artifact.value, hint: v(f, "hint"), flag: v(f, "flag") });
  toast(t("ctf_saved"));
  route();
};

actions["del-ctf"] = async (el) => {
  if (!confirm(t("confirm_lib"))) return;
  await api("DELETE", `/api/admin/ctf/${el.dataset.id}`);
  route();
};


/* ====================================== round 5: sign-in, enrolment, signature, guides */

Object.assign(T, {
  oauth_error_state: ["Sign-in expired or was tampered with. Please try again.", "سائن ان کی مدت ختم ہو گئی یا تبدیل ہو گیا۔ دوبارہ کوشش کریں۔"],
  oauth_error_unverified: ["Your Google email address is not verified.", "آپ کا Google ای میل پتہ تصدیق شدہ نہیں ہے۔"],
  oauth_error_provider: ["The sign-in provider could not be reached. Try again or use email.", "سائن ان فراہم کنندہ تک رسائی نہیں ہو سکی۔ دوبارہ کوشش کریں یا ای میل استعمال کریں۔"],
  sign_in_with: ["Continue with {p}", "{p} کے ساتھ جاری رکھیں"],
  or_continue: ["or continue with", "یا جاری رکھیں"],
  oauth_none: ["Gmail and GitHub sign-in are not configured on this server.", "اس سرور پر Gmail اور GitHub سائن ان ترتیب نہیں دیا گیا۔"],
  email_label: ["Email (optional; used to match your Gmail or GitHub account)", "ای میل (اختیاری؛ Gmail یا GitHub اکاؤنٹ سے میچ کرنے کے لیے)"],
  verify_portal_link: ["Verify a certificate", "سرٹیفکیٹ کی تصدیق کریں"],
  verify_portal: ["Verification portal", "تصدیقی پورٹل"],
  verify_portal_title: ["Check a certificate", "سرٹیفکیٹ چیک کریں"],
  verify_portal_text: ["Enter the certificate code (PCSP-XXXXXXXX) to confirm it was issued by VigilCore Academy.", "سرٹیفکیٹ کوڈ (PCSP-XXXXXXXX) درج کریں تاکہ تصدیق ہو سکے کہ یہ VigilCore Academy نے جاری کیا۔"],
  cert_code: ["Certificate code", "سرٹیفکیٹ کوڈ"],
  verify_btn: ["Verify certificate", "سرٹیفکیٹ کی تصدیق کریں"],
  issued_by: ["Issued by {o}", "{o} کی جانب سے جاری"],
  programme_title: ["Professional Cyber Security Programme", "پروفیشنل سائبر سیکیورٹی پروگرام"],
  sig_title: ["Chief Executive Officer", "چیف ایگزیکٹو آفیسر"],
  enrolment_title: ["Programme enrolment", "پروگرام میں اندراج"],
  enrolled: ["Enrolled", "اندراج شدہ"],
  enroll_btn: ["Enrol in the programme", "پروگرام میں داخلہ لیں"],
  enrolled_toast: ["You are enrolled", "آپ کا اندراج ہو گیا"],
  email_on_file: ["Email on file", "محفوظ ای میل"],
  linked_accounts: ["Linked sign-in accounts", "منسلک سائن ان اکاؤنٹس"],
  guides_title: ["Guides", "رہنمائی"],
  guides_sub: ["The full training guide, the portfolio guide and the GitHub showcase guide.", "مکمل تربیتی گائیڈ، پورٹ فولیو گائیڈ اور GitHub شوکیس گائیڈ۔"],
  guide_training: ["Training guide (every lesson, course, link and video)", "تربیتی گائیڈ (ہر سبق، کورس، لنک اور ویڈیو)"],
  guide_portfolio: ["Portfolio guide", "پورٹ فولیو گائیڈ"],
  guide_github: ["GitHub showcase guide", "GitHub شوکیس گائیڈ"],
  export_title: ["Learner database export", "طالب علم ڈیٹا بیس ایکسپورٹ"],
  export_sub: ["Every learner, enrolment, progress, quiz, attendance and certificate in one CSV file.", "ہر طالب علم، اندراج، پیش رفت، کوئز، حاضری اور سرٹیفکیٹ ایک CSV فائل میں۔"],
  export_btn: ["Download CSV", "CSV ڈاؤن لوڈ کریں"],
});

// Sign-in buttons appear only for providers the server has configured.
async function loadSignInOptions() {
  const box = document.getElementById("oauth-buttons");
  try {
    const { providers } = await api("GET", "/api/oauth/providers");
    if (!box) return;
    box.innerHTML = providers.length
      ? providers.map((p) => `<a class="btn oauth ${esc(p.id)}" href="/api/oauth/${esc(p.id)}/start">${t("sign_in_with", { p: esc(p.label) })}</a>`).join("")
      : `<p class="muted tiny">${t("oauth_none")}</p>`;
  } catch (_) {
    if (box) box.innerHTML = "";
  }
}

forms.register = async (f) => {
  const d = await api("POST", "/api/register", {
    name: v(f, "name"), username: v(f, "username"), password: f.elements.password.value,
    email: v(f, "email"), phone: v(f, "phone"), cnic: v(f, "cnic") });
  toast(d.message || "OK");
  location.hash = "#/dashboard";
  route();
};

actions.enroll = async () => {
  await api("POST", "/api/enroll");
  toast(t("enrolled_toast"));
  route();
};

// Signature and signatory on every certificate sheet (the printed PDF carries them too).
const certWithSignature = PAGES.certificate;
PAGES.certificate = async (arg, me) => {
  const html = await certWithSignature(arg, me);
  const d = await api("GET", "/api/certificate");
  if (!d.certificate || !d.signatory) return html;
  return html.replace("</article>", `<div class="signatory">${signatureImg(d.signatory)}</div></article>`);
};

// Account page: enrolment status, email on file and linked sign-in accounts.
const settingsBase = PAGES.settings;
PAGES.settings = async (arg, me) => {
  const { enrollment, linked_accounts: linked, user } = await api("GET", "/api/account");
  const base = await settingsBase(arg, me);
  return base + `<section class="card narrow"><h2>${t("enrolment_title")}</h2>
    ${enrollment
      ? `<p>${chip(t("enrolled"), "ok")} <small class="muted">${esc(enrollment.enrolled_at)} · ${esc(enrollment.source)}</small></p>`
      : `<button class="btn" data-action="enroll">${t("enroll_btn")}</button>`}
    <p class="muted">${t("email_on_file")}: ${esc(user.email || "—")}</p>
    <p class="muted">${t("linked_accounts")}: ${linked.length ? linked.map(esc).join(", ") : "—"}</p>
  </section>`;
};

// Projects page: links to the three guides.
const projectsBase = PAGES.projects;
PAGES.projects = async (arg, me) => (await projectsBase(arg, me)) + `
  <section class="card"><h2>${t("guides_title")}</h2><p class="muted">${t("guides_sub")}</p>
    <ul class="linklist">
      <li><a href="/docs/TRAINING_GUIDE.md" target="_blank" rel="noopener">${t("guide_training")} ↗</a></li>
      <li><a href="/docs/PORTFOLIO_GUIDE.md" target="_blank" rel="noopener">${t("guide_portfolio")} ↗</a></li>
      <li><a href="/docs/GITHUB_SHOWCASE_GUIDE.md" target="_blank" rel="noopener">${t("guide_github")} ↗</a></li>
    </ul></section>`;

// Admin: one-click export of every learner record.
const adminBeforeExport = PAGES.admin;
PAGES.admin = async (arg, me) => (await adminBeforeExport(arg, me)) + `
  <section class="card"><h2>${t("export_title")}</h2><p class="muted">${t("export_sub")}</p>
    <a class="btn blue" href="/api/admin/export/users.csv">${t("export_btn")}</a></section>`;


/* ============================================ round 6: approval, quizzes, certificate sample, badges, internship */

Object.assign(T, {
  k_programme: ["Programme", "پروگرام"],
  phone_label: ["Phone number", "فون نمبر"],
  cnic_label: ["ID card number (CNIC)", "شناختی کارڈ نمبر (CNIC)"],
  pending_title: ["Awaiting admin approval", "ایڈمن کی منظوری کا انتظار"],
  pending_text: ["Your details were received. The course opens once an admin approves your registration. You can explore the portal meanwhile.",
    "آپ کی تفصیلات موصول ہو گئیں۔ ایڈمن کی منظوری کے بعد کورس کھلے گا۔ اس دوران آپ پورٹل دیکھ سکتے ہیں۔"],
  pending_rejected: ["Your registration was not approved. Check your details in Account, or contact the admin.",
    "آپ کی رجسٹریشن منظور نہیں ہوئی۔ اکاؤنٹ میں اپنی تفصیلات دیکھیں یا ایڈمن سے رابطہ کریں۔"],
  pending_cta: ["Go to Account", "اکاؤنٹ پر جائیں"],
  sample_title: ["Certificate preview", "سرٹیفکیٹ کا نمونہ"],
  sample_watermark: ["SAMPLE · NOT A VALID CERTIFICATE", "نمونہ · درست سرٹیفکیٹ نہیں"],
  sample_note: ["This is a sample only. Your certificate is issued after admin approval and completion of the programme.",
    "یہ صرف نمونہ ہے۔ آپ کا سرٹیفکیٹ ایڈمن کی منظوری اور پروگرام مکمل کرنے کے بعد جاری ہوگا۔"],
  start_quiz: ["Start my quiz", "میرا کوئز شروع کریں"],
  quiz_unique: ["Your questions are drawn for you alone. Every attempt gets a fresh set.",
    "آپ کے سوالات صرف آپ کے لیے چنے جاتے ہیں۔ ہر کوشش پر نیا سیٹ ملتا ہے۔"],
  quiz_new_started: ["Your personal quiz is ready", "آپ کا ذاتی کوئز تیار ہے"],
  download_png: ["Download PNG", "PNG ڈاؤن لوڈ"],
  badge_public_title: ["Verified badge", "تصدیق شدہ بیج"],
  badge_holder: ["Earned by", "حاصل کنندہ"],
  badge_not_found: ["This badge link is not valid.", "یہ بیج کا لنک درست نہیں ہے۔"],
  news_cat_all: ["All", "سب"],
  news_cat_attacks: ["Cyber attacks", "سائبر حملے"],
  news_cat_vulnerabilities: ["Vulnerabilities", "کمزوریاں"],
  news_cat_ai: ["AI and security", "AI اور سیکیورٹی"],
  news_cat_policy: ["Policy", "پالیسی"],
  news_cat_general: ["General", "عمومی"],
  nav_internship: ["Internship", "انٹرن شپ"],
  internship_title: ["Six-month internship", "چھ ماہ کی انٹرن شپ"],
  internship_sub: ["Complete the monthly tasks, upload your files, and finish with a full portfolio.",
    "ماہانہ کام مکمل کریں، فائلیں اپلوڈ کریں، اور مکمل پورٹ فولیو کے ساتھ ختم کریں۔"],
  internship_duration: ["Duration: {m} months", "مدت: {m} ماہ"],
  internship_guidelines: ["Guidelines", "رہنمائی"],
  internship_trainer: ["Your trainer", "آپ کے ٹرینر"],
  trainer_phone: ["Phone", "فون"],
  trainer_email: ["Email", "ای میل"],
  trainer_name: ["Trainer name", "ٹرینر کا نام"],
  internship_status: ["Your application", "آپ کی درخواست"],
  internship_apply: ["Apply for the internship", "انٹرن شپ کے لیے درخواست دیں"],
  internship_apply_done: ["Application sent. The admin will review it.", "درخواست بھیج دی گئی۔ ایڈمن جائزہ لیں گے۔"],
  internship_locked: ["Available after your registration is approved.", "آپ کی رجسٹریشن منظور ہونے کے بعد دستیاب۔"],
  internship_progress: ["{d} of {t} tasks approved", "{t} میں سے {d} کام منظور"],
  internship_tasks: ["Monthly tasks", "ماہانہ کام"],
  internship_month: ["Month {m}", "ماہ {m}"],
  internship_submit: ["Submit task", "کام جمع کریں"],
  internship_notes: ["Notes", "نوٹس"],
  internship_file: ["File", "فائل"],
  internship_feedback: ["Trainer feedback", "ٹرینر کی رائے"],
  internship_st_pending: ["Waiting for review", "جائزے کا انتظار"],
  internship_st_approved: ["Approved", "منظور"],
  internship_st_rejected: ["Not approved", "منظور نہیں"],
  internship_st_completed: ["Completed", "مکمل"],
  task_not_started: ["Not submitted", "جمع نہیں"],
  task_submitted: ["Submitted", "جمع ہو گیا"],
  task_approved: ["Approved", "منظور"],
  task_needs_work: ["Needs work", "بہتری درکار"],
  details_title: ["Your identity details", "آپ کی شناختی تفصیلات"],
  details_sub: ["Needed for approval. Once approved, these details are locked.", "منظوری کے لیے درکار ہیں۔ منظوری کے بعد یہ تفصیلات بند ہو جاتی ہیں۔"],
  details_save: ["Save details", "تفصیلات محفوظ کریں"],
  details_locked: ["Your details are locked after approval.", "منظوری کے بعد آپ کی تفصیلات بند ہیں۔"],
  admin_reg_title: ["Registrations awaiting approval", "منظوری کی منتظر رجسٹریشنز"],
  admin_reg_sub: ["Identity numbers are masked. Revealing them is recorded in the audit log.",
    "شناختی نمبر چھپائے گئے ہیں۔ انہیں ظاہر کرنا آڈٹ لاگ میں درج ہوتا ہے۔"],
  reg_joined: ["Joined", "شامل ہوا"],
  reg_reveal: ["Reveal", "ظاہر کریں"],
  reg_approve: ["Approve", "منظور کریں"],
  reg_reject: ["Reject", "مسترد کریں"],
  reg_reason_prompt: ["Reason for rejection (shown to the admin log):", "مسترد کرنے کی وجہ (ایڈمن لاگ میں درج):"],
  reg_empty: ["No registrations waiting.", "کوئی رجسٹریشن منتظر نہیں۔"],
  admin_intern_title: ["Internship management", "انٹرن شپ کا انتظام"],
  intern_settings: ["Programme details shown to learners", "طلبہ کو دکھائی جانے والی تفصیلات"],
  intern_title_label: ["Programme title", "پروگرام کا عنوان"],
  intern_duration_label: ["Duration (months)", "مدت (ماہ)"],
  intern_guidelines_label: ["Guidelines", "رہنمائی"],
  intern_save: ["Save internship details", "انٹرن شپ کی تفصیلات محفوظ کریں"],
  intern_applications: ["Applications", "درخواستیں"],
  intern_queue: ["Task submissions to review", "جائزے کے لیے جمع شدہ کام"],
  intern_review_ok: ["Approve task", "کام منظور کریں"],
  intern_review_fix: ["Needs work", "بہتری درکار"],
  intern_empty: ["Nothing waiting.", "کچھ منتظر نہیں۔"],
  admin_news_title: ["Post news or an alert", "خبر یا الرٹ شائع کریں"],
  admin_news_help: ["Posts appear for every learner in Live Updates. Use a web link when you have one.",
    "پوسٹ ہر طالب علم کو لائیو اپڈیٹس میں دکھائی دیتی ہے۔ جب ممکن ہو ویب لنک دیں۔"],
  news_title_label: ["Headline", "سرخی"],
  news_link_label: ["Link (optional)", "لنک (اختیاری)"],
  news_source_label: ["Source", "ماخذ"],
  news_category_label: ["Category", "زمرہ"],
  news_post_btn: ["Publish to Live Updates", "لائیو اپڈیٹس میں شائع کریں"],
  admin_audit_title: ["Audit log", "آڈٹ لاگ"],
  audit_at: ["When", "کب"],
  audit_actor: ["Admin", "ایڈمن"],
  audit_action: ["Action", "عمل"],
  audit_target: ["Target", "ہدف"],
  audit_detail: ["Detail", "تفصیل"],
  audit_empty: ["No entries yet.", "ابھی کوئی اندراج نہیں۔"],
});

// Quizzes: each learner starts their own set. Answers are only ever checked on the server.
async function quizzesPage() {
  const { quizzes: list } = await api("GET", "/api/quizzes");
  const passed = list.filter((q) => q.result && q.result.passed).length;
  const attempted = list.filter((q) => q.result).length;
  return `
    <header class="pagehead quiz-hero">
      <div><span class="kicker">${t("k_assessment")}</span><h1>${t("quizzes_title")}</h1>
        <p class="muted">${t("quiz_unique")}</p></div>
      <div class="quiz-summary">
        <div class="quiz-pill">${t("attempted")}<b>${attempted}/${list.length}</b></div>
        <div class="quiz-pill">${t("passed")}<b>${passed}/${list.length}</b></div>
      </div>
    </header>
    ${list.map((q, qi) => `
      <section class="card quiz" id="quiz-${q.id}">
        <div class="quiz-head">
          <div><span class="kicker">${t("module_of", { i: qi + 1, n: list.length })}</span><h2>${esc(q.title)}</h2></div>
          ${q.result ? chip(t("best_attempts", { p: q.result.percent, a: q.result.attempts }), q.result.passed ? "ok" : "warn") : chip(t("not_attempted"), "info")}
        </div>
        <div id="quiz-form-${q.id}"><button class="btn" data-action="start-quiz" data-id="${q.id}">${t("start_quiz")}</button></div>
        <div class="result-panel" id="res-${q.id}" hidden></div>
      </section>`).join("")}`;
}
PAGES.quizzes = quizzesPage;

actions["start-quiz"] = async (el) => {
  const id = el.dataset.id;
  const d = await api("POST", `/api/quizzes/${id}/start`);
  document.getElementById(`quiz-form-${id}`).innerHTML = `
    <form data-form="quiz-submit" data-quiz="${id}" data-session="${d.session_id}">
      <div class="quiz-progress">
        <div class="progress"><div class="qbar" style="width:0%"></div></div>
        <small class="qcount">${t("answered_of", { a: 0, t: d.questions.length })}</small>
      </div>
      ${d.questions.map((x, i) => `
        <fieldset class="qcard" data-qid="${i}">
          <legend><span class="qnum">${String(i + 1).padStart(2, "0")}</span>${esc(x.question)}</legend>
          <div class="options">${x.options.map((o, j) => `
            <label class="opt-card"><input type="radio" name="q${i}" value="${j}">
              <span class="letter">${LETTERS[j]}</span><span class="otext">${esc(o)}</span></label>`).join("")}
          </div>
        </fieldset>`).join("")}
      <div class="quiz-actions"><button class="btn" type="submit">${t("submit_answers")}</button></div>
    </form>`;
  toast(t("quiz_new_started"));
};

forms["quiz-submit"] = async (f) => {
  const quizId = Number(f.dataset.quiz);
  const answers = [...f.querySelectorAll("[data-qid]")].map((fs) => {
    const checked = fs.querySelector("input:checked");
    return checked ? Number(checked.value) : null;
  });
  const r = await api("POST", "/api/quizzes/submit", { session_id: Number(f.dataset.session), answers });
  renderQuizResult(quizId, r);
};

document.addEventListener("change", (e) => {
  if (e.target.matches && e.target.matches("input[type=radio]")) {
    const form = e.target.closest("form[data-form='quiz-submit']");
    if (form) updateQuizProgress(form);
  }
});

// Sign-in: a learner with an incomplete identity sees the details form on their account page.
const dashboardBase = PAGES.dashboard;
PAGES.dashboard = async (arg, me) => {
  const html = await dashboardBase(arg, me);
  if (me.role === "admin" || me.approval_status === "approved") return html;
  const text = me.approval_status === "rejected" ? t("pending_rejected") : t("pending_text");
  return `<section class="card warn pending-banner"><h2>${t("pending_title")}</h2><p>${text}</p>
    <a class="btn small blue" href="#/settings">${t("pending_cta")}</a></section>` + html;
};

const settingsWithDetails = PAGES.settings;
PAGES.settings = async (arg, me) => {
  const html = await settingsWithDetails(arg, me);
  const { user, identity_complete: complete } = await api("GET", "/api/account");
  if (user.role === "admin" || (complete && user.approval_status === "approved")) {
    return html + `<section class="card narrow"><p class="muted">${t("details_locked")}</p></section>`;
  }
  return html + `<section class="card narrow"><h2>${t("details_title")}</h2><p class="muted">${t("details_sub")}</p>
    <form data-form="details" class="stack">
      <label>${t("full_name")} <input name="full_name" required minlength="2" maxlength="80" value="${esc(user.name)}"></label>
      <label>${t("email_label")} <input name="email" type="email" required maxlength="254" value="${esc(user.email || "")}"></label>
      <label>${t("phone_label")} <input name="phone" required maxlength="20" placeholder="03XX XXXXXXX"></label>
      <label>${t("cnic_label")} <input name="cnic" required maxlength="15" inputmode="numeric" placeholder="35202-1234567-1"></label>
      <div><button class="btn" type="submit">${t("details_save")}</button></div>
    </form></section>`;
};

forms.details = async (f) => {
  await api("POST", "/api/enrolment-details", {
    full_name: v(f, "full_name"), email: v(f, "email"), phone: v(f, "phone"), cnic: v(f, "cnic") });
  toast(t("details_save"));
  route();
};

// Certificate: a sample with a watermark until the real certificate is earned.
function sampleSheet(me, sig) {
  return `<section class="sample-wrap">
    <p class="kicker">${t("sample_title")}</p>
    <article class="cert-sheet sample">
      <div class="sample-watermark" aria-hidden="true">${t("sample_watermark")}</div>
      <div class="cert-brand">${t("cert_brand")}</div>
      <h1>${t("cert_title")}</h1>
      <p>${t("certifies")}</p>
      <div class="name">${esc(me.name)}</div>
      <p>${t("completed_programme")}</p>
      <p class="muted">${t("cert_no")}: PCSP-XXXXXXXX</p>
      ${sig ? `<div class="signatory">${signatureImg(sig)}</div>` : ""}
    </article>
    <p class="muted tiny">${t("sample_note")}</p>
  </section>`;
}

const certWithSample = PAGES.certificate;
PAGES.certificate = async (arg, me) => {
  const html = await certWithSample(arg, me);
  const d = await api("GET", "/api/certificate");
  if (d.certificate) return html;
  return sampleSheet(me, d.signatory) + html;
};

// Badges: a PNG download and a public link on every earned badge.

function badgeSvg(icon, title, color) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
    <rect width="512" height="512" rx="48" fill="#05060a"/>
    <circle cx="256" cy="214" r="150" fill="#0b0d14" stroke="${color}" stroke-width="18"/>
    <text x="256" y="252" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="110" font-weight="700" fill="#ffffff">${esc(icon)}</text>
    <text x="256" y="430" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="34" fill="#e7e9f0">${esc(title)}</text>
    <text x="256" y="478" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="24" fill="#8b91a4">VigilCore Academy</text>
  </svg>`;
}

function svgToPng(svg, size) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      const canvas = document.createElement("canvas");
      canvas.width = size;
      canvas.height = size;
      canvas.getContext("2d").drawImage(img, 0, 0, size, size);
      resolve(canvas.toDataURL("image/png"));
    };
    img.onerror = () => reject(new Error("Could not draw the badge"));
    img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  });
}

const TIER_COLOR = { blue: "#3b82f6", red: "#ef4444", amber: "#f59e0b", gold: "#facc15" };

actions["download-badge"] = async (el) => {
  const png = await svgToPng(badgeSvg(el.dataset.icon, el.dataset.title, TIER_COLOR[el.dataset.tier] || "#3b82f6"), 512);
  const a = document.createElement("a");
  a.href = png;
  a.download = `vigilcore-badge-${el.dataset.token}.png`;
  document.body.appendChild(a);
  a.click();
  a.remove();
};

actions["share-badge"] = (el) => {
  const box = document.getElementById("badge-share");
  if (!box) return;
  const name = el.dataset.name;
  const url = el.dataset.token ? `${location.origin}/#/badge/${el.dataset.token}` : location.origin + "/";
  box.innerHTML = `<section class="card share"><h2>${t("share_badge_title")}</h2>
    <p><b>${esc(name)}</b></p>${shareRow(t("badge_share_text", { name }), url)}</section>`;
  box.scrollIntoView({ behavior: "smooth", block: "center" });
};

function badgeIconFromId(id) {
  const [kind, key] = id.split("-");
  if (kind === "week") return `W${key}`;
  if (kind === "module") return `M${key}`;
  if (kind === "track") return "TR";
  if (id === "cert") return "★";
  return id === "ctf-all" ? "CTF" : `${key}F`;
}

async function badgePublicView(token) {
  const shellWrap = (inner) => `
    <div class="auth-page"><div class="auth-bg" aria-hidden="true"></div>
      <div class="auth-top">${langSwitch()}</div>
      <section class="auth-card verify-card">${brandHtml()}${inner}</section>${footer()}</div>`;
  try {
    const [r, c] = await Promise.all([api("GET", `/api/public/badge/${encodeURIComponent(token)}`), loadContent()]);
    const title = badgeName(r.badge_id, c);
    const url = `${location.origin}/#/badge/${token}`;
    app.innerHTML = shellWrap(`
      <span class="kicker">${t("badge_public_title")}</span>
      <div class="badge-hero"><span class="medal">${esc(badgeIconFromId(r.badge_id))}</span></div>
      <h1>${esc(title)}</h1>
      <p>${t("badge_holder")}: <b>${esc(r.holder)}</b></p>
      <p class="muted">${t("issued_on", { d: esc(String(r.earned_at).slice(0, 10)) })} · ${esc(r.issuer)}</p>
      ${shareRow(t("badge_share_text", { name: title }), url)}`);
  } catch (_) {
    app.innerHTML = shellWrap(`<span class="kicker">${t("not_verified")}</span><h1>${esc(token)}</h1><p>${t("badge_not_found")}</p>`);
  }
}


/* ----------------------------------------------- internship (learner) */

async function internshipPage() {
  const d = await api("GET", "/api/internship");
  const st = d.settings;
  const app = d.application;
  const done = new Set(d.approved_task_ids);
  const pct = d.total_tasks ? Math.round(done.size / d.total_tasks * 100) : 0;
  const approved = app && (app.status === "approved" || app.status === "completed");
  const subFor = (taskId) => d.submissions.find((x) => x.task_id === taskId);
  const statusText = (sub) => !sub ? t("task_not_started")
    : sub.status === "approved" ? t("task_approved")
    : sub.status === "needs_work" ? t("task_needs_work") : t("task_submitted");
  const months = [...new Set(d.tasks.map((x) => x.month))];
  return `
    <header class="pagehead"><span class="kicker">${t("k_programme")}</span><h1>${t("internship_title")}</h1>
      <p class="muted">${t("internship_sub")}</p></header>
    <section class="card"><h2>${esc(st.title)}</h2>
      <p>${t("internship_duration", { m: st.duration_months })}</p>
      <h4>${t("internship_guidelines")}</h4><p class="guidelines">${esc(st.guidelines)}</p>
      <h4>${t("internship_trainer")}</h4>
      <p><b>${esc(st.trainer_name)}</b><br>
        ${t("trainer_phone")}: <a href="tel:${esc(st.trainer_phone)}">${esc(st.trainer_phone)}</a><br>
        ${t("trainer_email")}: <a href="mailto:${esc(st.trainer_email)}">${esc(st.trainer_email)}</a></p>
    </section>
    <section class="card"><h2>${t("internship_status")}</h2>
      ${app ? `<p>${chip(t("internship_st_" + app.status), app.status === "rejected" ? "bad" : "ok")}</p>` : `<p class="muted">${t("internship_locked")}</p>`}
      ${!app ? `<form data-form="internship-apply"><button class="btn" type="submit">${t("internship_apply")}</button></form>` : ""}
      <p class="muted" style="margin-top:.6rem">${t("internship_progress", { d: done.size, t: d.total_tasks })}</p>
      ${progressBar(pct)}
    </section>
    <h2 style="margin-top:1rem">${t("internship_tasks")}</h2>
    ${months.map((m) => `
      <h3 class="level-head">${t("internship_month", { m })}</h3>
      <div class="grid2">${d.tasks.filter((x) => x.month === m).map((task) => {
        const sub = subFor(task.id);
        const isDone = done.has(task.id);
        return `<article class="card course ${isDone ? "done" : ""}">
          <div class="row" style="justify-content:space-between">${chip(statusText(sub), isDone ? "ok" : sub && sub.status === "needs_work" ? "bad" : "info")}</div>
          <h3>${esc(task.title)}</h3>
          <p>${esc(task.description)}</p>
          ${sub && sub.feedback ? `<p class="muted"><b>${t("internship_feedback")}:</b> ${esc(sub.feedback)}</p>` : ""}
          ${approved && !isDone ? `
            <form data-form="internship-task" data-task="${task.id}" class="stack">
              <label>${t("internship_notes")} <textarea name="body" rows="3" maxlength="5000"></textarea></label>
              <label>${t("internship_file")} <input type="file" name="file"></label>
              <button class="btn small" type="submit">${t("internship_submit")}</button>
            </form>` : ""}
        </article>`;
      }).join("")}</div>`).join("")}`;
}
PAGES.internship = internshipPage;

forms["internship-apply"] = async () => {
  await api("POST", "/api/internship/apply");
  toast(t("internship_apply_done"));
  route();
};

forms["internship-task"] = async (f) => {
  const file = f.elements.file.files[0];
  const payload = { body: f.elements.body.value };
  if (file) {
    if (file.size > 8 * 1024 * 1024) throw new Error(t("file_too_big"));
    payload.filename = file.name;
    payload.file_base64 = await readBase64(file);
  }
  await api("POST", `/api/internship/tasks/${f.dataset.task}/submit`, payload);
  toast(t("submitted"));
  route();
};

NAV.splice(NAV.findIndex(([key]) => key === "projects") + 1, 0, ["internship", "nav_internship"]);

/* ----------------------------------------------------- admin: operations */

async function adminOpsBlock() {
  const [reg, intern, audit] = await Promise.all([
    api("GET", "/api/admin/registrations?status=pending"),
    api("GET", "/api/admin/internship"),
    api("GET", "/api/admin/audit"),
  ]);
  const st = intern.settings;
  return `
    <section class="card"><h2>${t("admin_reg_title")}</h2><p class="muted">${t("admin_reg_sub")}</p>
      ${reg.registrations.length ? `<div class="scroll"><table class="table">
        <thead><tr><th>${t("full_name")}</th><th>${t("col_user")}</th><th>${t("email_label")}</th>
          <th>${t("phone_label")}</th><th>${t("cnic_label")}</th><th>${t("reg_joined")}</th><th>${t("col_actions")}</th></tr></thead>
        <tbody>${reg.registrations.map((r) => `<tr>
          <td>${esc(r.name)}</td><td>${esc(r.username)}</td><td>${esc(r.email || "—")}</td>
          <td><span class="reveal-${r.id}">${esc(r.phone)}</span></td>
          <td>${esc(r.cnic)}</td><td>${esc(String(r.created_at).slice(0, 10))}</td>
          <td class="actions">
            <button class="btn small blue" data-action="reg-reveal" data-id="${r.id}">${t("reg_reveal")}</button>
            <button class="btn small" data-action="reg-approve" data-id="${r.id}">${t("reg_approve")}</button>
            <button class="btn small danger" data-action="reg-reject" data-id="${r.id}">${t("reg_reject")}</button>
          </td></tr>`).join("")}</tbody></table></div>` : `<p class="muted">${t("reg_empty")}</p>`}
    </section>

    <section class="card"><h2>${t("admin_intern_title")}</h2>
      <h3>${t("intern_settings")}</h3>
      <form data-form="intern-settings" class="stack">
        <label>${t("intern_title_label")} <input name="title" required minlength="5" maxlength="120" value="${esc(st.title)}"></label>
        <label>${t("intern_duration_label")} <input name="duration_months" type="number" min="1" max="12" value="${st.duration_months}"></label>
        <label>${t("intern_guidelines_label")} <textarea name="guidelines" rows="4" required minlength="10" maxlength="4000">${esc(st.guidelines)}</textarea></label>
        <div class="inline">
          <label>${t("trainer_name")} <input name="trainer_name" required minlength="2" maxlength="80" value="${esc(st.trainer_name)}"></label>
          <label>${t("trainer_phone")} <input name="trainer_phone" required maxlength="20" value="${esc(st.trainer_phone)}"></label>
          <label>${t("trainer_email")} <input name="trainer_email" type="email" required maxlength="254" value="${esc(st.trainer_email)}"></label>
        </div>
        <div><button class="btn" type="submit">${t("intern_save")}</button></div>
      </form>
      <h3 style="margin-top:1rem">${t("intern_applications")}</h3>
      ${intern.applications.length ? `<div class="scroll"><table class="table"><thead><tr><th>${t("full_name")}</th><th>${t("col_user")}</th><th>${t("status")}</th><th></th></tr></thead><tbody>
        ${intern.applications.map((a) => `<tr><td>${esc(a.name)}</td><td>${esc(a.username)}</td><td>${chip(t("internship_st_" + a.status), a.status === "rejected" ? "bad" : "ok")}</td>
          <td class="actions">
            <button class="btn small" data-action="intern-decide" data-id="${a.user_id}" data-status="approved">${t("reg_approve")}</button>
            <button class="btn small danger" data-action="intern-decide" data-id="${a.user_id}" data-status="rejected">${t("reg_reject")}</button>
          </td></tr>`).join("")}</tbody></table></div>` : `<p class="muted">${t("intern_empty")}</p>`}
      <h3 style="margin-top:1rem">${t("intern_queue")}</h3>
      ${intern.queue.length ? intern.queue.map((q) => `
        <div class="card review">
          <div><b>${esc(q.name)}</b> · W${q.month} · ${esc(q.task_title)} ${chip(t(q.status === "approved" ? "task_approved" : q.status === "needs_work" ? "task_needs_work" : "task_submitted"), q.status === "approved" ? "ok" : "info")}</div>
          ${q.body ? `<p>${esc(q.body)}</p>` : ""}
          ${q.has_file ? `<p><a href="/api/internship/submissions/${q.id}/file">${t("download")} ${esc(q.filename)}</a></p>` : ""}
          <form data-form="intern-review" data-id="${q.id}" class="inline">
            <input name="feedback" maxlength="2000" placeholder="${t("internship_feedback")}" value="${esc(q.feedback || "")}">
            <button class="btn small" name="status" value="approved" type="submit">${t("intern_review_ok")}</button>
            <button class="btn small danger" name="status" value="needs_work" type="submit">${t("intern_review_fix")}</button>
          </form>
        </div>`).join("") : `<p class="muted">${t("intern_empty")}</p>`}
    </section>

    <section class="card"><h2>${t("admin_news_title")}</h2><p class="muted">${t("admin_news_help")}</p>
      <form data-form="news-post" class="stack">
        <label>${t("news_title_label")} <input name="title" required minlength="5" maxlength="300"></label>
        <label>${t("news_link_label")} <input name="link" maxlength="500" placeholder="https://..."></label>
        <div class="inline">
          <label>${t("news_source_label")} <input name="source" maxlength="120" value="VigilCore Academy"></label>
          <label>${t("news_category_label")} <select name="category">
            <option value="attacks">${t("news_cat_attacks")}</option><option value="vulnerabilities">${t("news_cat_vulnerabilities")}</option>
            <option value="ai">${t("news_cat_ai")}</option><option value="policy">${t("news_cat_policy")}</option>
            <option value="general">${t("news_cat_general")}</option></select></label>
        </div>
        <div><button class="btn" type="submit">${t("news_post_btn")}</button></div>
      </form>
    </section>

    <section class="card"><h2>${t("admin_audit_title")}</h2>
      ${audit.entries.length ? `<div class="scroll"><table class="table"><thead><tr><th>${t("audit_at")}</th><th>${t("audit_actor")}</th><th>${t("audit_action")}</th><th>${t("audit_target")}</th><th>${t("audit_detail")}</th></tr></thead><tbody>
        ${audit.entries.slice(0, 60).map((e) => `<tr><td>${esc(e.at)}</td><td>${esc(e.actor || "—")}</td><td>${esc(e.action)}</td><td>${esc(e.target)}</td><td>${esc(e.detail)}</td></tr>`).join("")}
        </tbody></table></div>` : `<p class="muted">${t("audit_empty")}</p>`}
    </section>`;
}

const adminBeforeOps = PAGES.admin;
PAGES.admin = async (arg, me) => (await adminBeforeOps(arg, me)) + (await adminOpsBlock());

actions["reg-reveal"] = async (el) => {
  const d = await api("POST", `/api/admin/registrations/${el.dataset.id}/reveal`);
  const cell = document.querySelector(`.reveal-${el.dataset.id}`);
  if (cell) cell.textContent = `${d.phone} · ${d.cnic}`;
};
actions["reg-approve"] = async (el) => {
  await api("POST", `/api/admin/registrations/${el.dataset.id}/approve`);
  toast(t("reg_approve"));
  route();
};
actions["reg-reject"] = async (el) => {
  const reason = prompt(t("reg_reason_prompt"));
  if (!reason) return;
  await api("POST", `/api/admin/registrations/${el.dataset.id}/reject`, { reason });
  route();
};
actions["intern-decide"] = async (el) => {
  await api("POST", `/api/admin/internship/applications/${el.dataset.id}`, { status: el.dataset.status });
  route();
};

forms["intern-settings"] = async (f) => {
  await api("PUT", "/api/admin/internship/settings", {
    title: v(f, "title"), duration_months: Number(f.elements.duration_months.value),
    guidelines: f.elements.guidelines.value, trainer_name: v(f, "trainer_name"),
    trainer_phone: v(f, "trainer_phone"), trainer_email: v(f, "trainer_email") });
  toast(t("intern_save"));
  route();
};

// The review buttons record which one was pressed (see the click handler below).
forms["intern-review"] = async (f) => {
  const status = f.dataset.status || "needs_work";
  await api("POST", `/api/admin/internship/submissions/${f.dataset.id}/review`, {
    status, feedback: v(f, "feedback") });
  route();
};

forms["news-post"] = async (f) => {
  await api("POST", "/api/admin/news", {
    title: v(f, "title"), link: v(f, "link"), source: v(f, "source"), category: f.elements.category.value });
  toast(t("news_post_btn"));
  route();
};

document.addEventListener("click", (e) => {
  const button = e.target.closest && e.target.closest("button[name=status]");
  if (button && button.form) button.form.dataset.status = button.value;
});
