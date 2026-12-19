#!/usr/bin/env python3
"""Build the training guide from the same content the portal uses.

Usage: python3 scripts/build_guide.py
Writes static/docs/TRAINING_GUIDE.md. CTF flags and challenge scenarios are never written to the guide.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import content  # noqa: E402

OUT = ROOT / "static" / "docs" / "TRAINING_GUIDE.md"


def bullets(items):
    return "\n".join(f"- {x}" for x in items)


def build():
    out = []
    add = out.append
    add("# VigilCore Academy: Training Guide\n")
    add("**Cyber Security Professional Programme**, 26 weeks, from beginner to job-ready.\n")
    add("This guide lists every week, module, course, material, video, link, project, and event in the programme. "
        "Use it with the portal: the portal is where you submit work, take quizzes and earn badges.\n")

    add("## 1. Programme at a glance\n")
    p = content.PROGRAMME
    add(f"- Duration: {p['weeks']} weeks, {p['hours_per_week']}\n- Format: {p['format']}\n"
        f"- Entry requirement: {p['entry_requirement']}\n- Lab computer: {p['lab_hardware']}\n"
        f"- Standards aligned: {', '.join(p['standards'])}\n")
    add("**To complete the programme you need:**\n")
    add(bullets(p["completion"]) + "\n")
    add(f"**Graduate outputs:** {p['graduate_outputs']}.\n")

    add("## 2. How to use this programme\n")
    add(bullets([
        "Work in order: finish each week's lesson, lab and evidence before moving on.",
        "Mark a week complete only when its evidence is submitted. Each completed week earns a badge.",
        "Use the Library for videos and materials. Watch a video once for the idea, then repeat the lab from memory.",
        "Keep a learning log: one line per session with what you did, what broke and how you fixed it.",
        "Submit evidence through Assignments, using the week's number, so your instructor can review it.",
        "Take each module quiz after its module. The pass mark is 60%, and retakes are unlimited.",
        "Practise in the CTF Arena every week. Real-world challenges build the habits the labs teach.",
    ]) + "\n")

    add("## 3. Video guidelines\n")
    add(bullets([
        "Before you watch: read the week's topics so you know what to look for.",
        "While you watch: pause to predict the next step, then check it on screen.",
        "After you watch: do the lab without the video, and write down each step from memory.",
        "Pause and rewatch any section on subnetting, packet flow or permissions. These are the most common stumbling points.",
        "Only use videos from trusted sources. Check the channel name and the date, and prefer current material for tools that change often.",
        "Never copy commands or configurations from a video into a live system you do not own or are not authorised to test.",
    ]) + "\n")

    add("## 4. Phases and gates\n")
    for ph in content.PHASES:
        add(f"### {ph['title']} (weeks {ph['weeks']})\n\n{ph['summary']}\n")
    add("**Gates:**\n")
    add(bullets([f"Week {g['week']}: {g['text']}" for g in content.GATES]) + "\n")

    add("## 5. Assessment\n")
    add("| Component | Weight |\n|---|---|\n" +
        "\n".join(f"| {a['label']} | {a['weight']}% |" for a in content.ASSESSMENT) + "\n")
    add("Grade bands: " + ", ".join(f"{b['label']} {b['min']}+" for b in content.GRADE_BANDS[:-1])
        + f", Refer below {content.GRADE_BANDS[-2]['min']}.\n")

    add("## 6. Modules\n")
    for m in content.MODULES:
        add(f"### {m['title']} (weeks {m['week_start']}–{m['week_end']})\n")
        add(m["extended"] + "\n")
        add("**Outcomes**\n\n" + bullets(m["outcomes"]) + "\n")
        add("**Tools:** " + ", ".join(m["tools"]) + "\n")

    add("## 7. Weekly lessons (all 26 weeks)\n")
    for lesson in content.LESSONS:
        module = next(m["title"] for m in content.MODULES if m["slug"] == lesson["module"])
        add(f"### Week {lesson['week']}: {lesson['title']}\n")
        add(f"*Module: {module}*\n")
        add("**Topics**\n\n" + bullets(lesson["topics"]) + "\n")
        add(f"**Hands-on lab:** {lesson['lab']}\n")
        add(f"**Evidence to submit:** {lesson['evidence']}\n")
        videos = [v for v in content.VIDEOS if v["week"] == lesson["week"]]
        if videos:
            add("**Videos:**\n\n" + bullets([f"[{v['title']}]({v['url']})" for v in videos]) + "\n")
        else:
            add("**Videos:** see the Library in the portal, or search for the topic on YouTube.\n")

    add("## 8. Training materials (cheat sheets and templates)\n")
    for r in [r for r in content.RESOURCES if r["kind"] == "material"]:
        add(f"### {r['title']}\n")
        add("```text\n" + r["body"] + "\n```\n")

    add("## 9. Reference links (official documentation)\n")
    add(bullets([f"[{r['title']}]({r['url']})" for r in content.RESOURCES if r["kind"] == "link"]) + "\n")

    add("## 10. Recommended English YouTube channels\n")
    add("Channel links are a starting point. Check each channel once, and prefer recent videos for fast-changing tools.\n")
    add(bullets([f"[{r['title'].replace('Channel: ', '')}]({r['url']})" for r in content.CHANNELS]) + "\n")

    add("## 11. Portfolio projects\n")
    for pr in content.PROJECTS:
        add(f"### Week {pr['week']}: {pr['title']}\n")
        add(pr["brief"] + "\n")
        add("**Deliverables**\n\n" + bullets(pr["deliverables"]) + "\n")
        add("**Skills:** " + ", ".join(pr["skills"]) + "\n")

    add("## 12. Career tracks and courses\n")
    add("Each track has beginner, intermediate and advanced courses. A track certificate is issued automatically "
        "when every course in the track is complete.\n")
    for track in content.TRACKS:
        add(f"### {track['title']}\n")
        add(f"*{track['audience']}.* {track['summary']}\n")
        for level in ["beginner", "intermediate", "advanced"]:
            courses = [c for c in content.COURSES if c["track"] == track["key"] and c["level"] == level]
            if not courses:
                continue
            add(f"**{level.title()}**\n")
            for c in courses:
                add(f"- **{c['title']}.** {c['summary']}")
                add("  - Topics: " + "; ".join(c["topics"]))
                add(f"  - Hands-on: {c['hands_on']}")
            add("")

    add("## 13. CTF Arena challenges\n")
    add("Challenge titles, categories and difficulty are listed here. The scenarios and flags are "
        "only shown inside the portal, so you have to work them out yourself.\n")
    add("| Challenge | Category | Difficulty | Points |\n|---|---|---|---|\n" +
        "\n".join(f"| {c['title']} | {c['category']} | {c['difficulty']} | {c['points']} |"
                  for c in content.CTF_CHALLENGES) + "\n")
    add("**Real-world CTF platforms to practise on:**\n")
    add(bullets([f"[{p['name']}]({p['url']}): {p['note']}" for p in content.CTF_PLATFORMS]) + "\n")

    add("## 14. Hackathons and CTF competitions\n")
    add("Dates change. Always check the event page before you plan around a date.\n")
    for e in content.EVENTS:
        when = e["starts_on"] or "date to be confirmed"
        if e["starts_on"] and e["ends_on"] and e["ends_on"] != e["starts_on"]:
            when = f"{e['starts_on']} to {e['ends_on']}"
        add(f"- **{e['title']}** ({e['kind']}), {when}. {e['note']} [Event page]({e['url']})")
    add("")

    add("## 15. Certification path\n")
    add(bullets([f"Week {c['week']}: {c['name']} ({c['provider']})" for c in content.CERTIFICATIONS]) + "\n")
    add("Your certificate is issued when you complete the programme, and it can be verified in the portal. "
        f"It is signed by {content.PROGRAMME['signatory']['name']}, "
        f"{content.PROGRAMME['signatory']['title']}, {content.PROGRAMME['signatory']['organisation']}.\n")

    add("## 16. Careers\n")
    for r in content.CAREERS:
        add(f"### {r['title']}\n\n{r['summary']}\n\n**Portfolio evidence:** " + "; ".join(r["portfolio"]) + "\n")

    add("## 17. Six-month internship\n")
    add("After approval you can apply for the internship. Each month has three tasks. Upload one file per task and "
        "your trainer reviews it. When every task is approved, your internship is marked complete. "
        "The trainer's contact details are shown in the portal and are set by the admin.\n")
    for task in content.INTERNSHIP_TASKS:
        add(f"- Month {task['month']}: **{task['title']}.** {task['description']}")
    add("")

    add("## 18. Further guides\n")
    add(bullets(["[Portfolio guide](/docs/PORTFOLIO_GUIDE.md)",
                 "[GitHub showcase guide](/docs/GITHUB_SHOWCASE_GUIDE.md)"]) + "\n")
    return "\n".join(out)


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    text = build()
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT} ({len(text)} characters)")
