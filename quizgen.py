"""Per-learner quiz generation.

Each quiz session draws a fresh set of questions and option orders from a cryptographically
seeded random source. Two learners, or the same learner on two attempts, do not get the same
set. Answers are kept on the server and checked there; the browser only sees the questions.
"""
import base64
import codecs
import hashlib
import ipaddress
import random

RNG = random.SystemRandom()  # OS-seeded: not predictable from the outside
QUESTIONS_PER_SESSION = 5


def _finish(q, correct, distractors, why, rng, fmt=str):
    """Four unique options, shuffled, with the correct index. Distractors come from the caller."""
    opts = [correct]
    for d in distractors:
        if len(opts) == 4:
            break
        if d != correct and d not in opts:
            opts.append(d)
    rng.shuffle(opts)
    return {"question": q, "options": [fmt(o) for o in opts], "correct_index": opts.index(correct),
            "explanation": why}


def gen_hosts(rng):
    p = rng.randint(24, 30)
    n = 2 ** (32 - p)
    return _finish(f"How many usable host addresses are in a /{p} network?", n - 2,
                   [n, n - 1, 2 * n - 2, n // 2 - 2, n // 2],
                   "Usable hosts = 2^(host bits) - 2, because the network and broadcast addresses are reserved.", rng)


def gen_network_addr(rng):
    p = rng.randint(24, 28)
    ip = f"10.{rng.randint(0, 255)}.{rng.randint(0, 255)}.{rng.randint(1, 254)}"
    net = ipaddress.ip_network(f"{ip}/{p}", strict=False)
    return _finish(f"What is the network address for {ip}/{p}?", str(net.network_address),
                   [ip, str(net.broadcast_address), str(net.network_address + net.num_addresses),
                    str(net.network_address - 1)],
                   "The network address is the host address with all host bits set to zero.", rng)


def gen_cidr(rng):
    p = rng.randint(24, 30)
    mask = str(ipaddress.ip_network(f"10.0.0.0/{p}").netmask)
    options = [p - 2, p - 1, p + 1, p + 2]
    return _finish(f"Which prefix length matches the subnet mask {mask}?", p,
                   [f"/{x}" for x in options] + [], "Count the 1 bits in the mask: 255 has 8, 255.255.255.192 has 26.", rng,
                   fmt=lambda x: f"/{x}" if isinstance(x, int) else x)


def gen_hex(rng):
    v = rng.randint(16, 255)
    return _finish(f"Convert 0x{v:02X} to decimal.", v,
                   [v + 16, v - 16, v + 1, int(f"{v:02X}"[::-1], 16), v + 10],
                   f"0x{v:02X} = {v // 16} x 16 + {v % 16}, which is {v}.", rng)


BASE64_WORDS = ["firewall", "analyst", "packet", "router", "switch", "malware", "phishing", "exploit",
                "tunnel", "kernel", "server", "backup"]


def gen_base64(rng):
    word = rng.choice(BASE64_WORDS)
    enc = base64.b64encode(word.encode()).decode()
    return _finish(f"Decode this Base64 string: {enc}", word,
                   rng.sample([w for w in BASE64_WORDS if w != word], 3),
                   "Base64 is an encoding, not encryption. Anyone can decode it.", rng)


def _shift(text, k):
    return "".join(chr((ord(c) - 97 + k) % 26 + 97) for c in text)


def gen_caesar(rng):
    word = rng.choice(BASE64_WORDS)
    k = rng.randint(1, 25)
    enc = _shift(word, k)
    return _finish(f"A word was shifted {k} letters forward (Caesar cipher): {enc}. What is the original?",
                   word, [_shift(enc, k), word[::-1], _shift(enc, k - 1 if k > 1 else 2), enc],
                   f"To undo a forward shift of {k}, shift each letter back by {k}.", rng)


def gen_hash_len(rng):
    lengths = {"MD5": 32, "SHA-1": 40, "SHA-256": 64, "SHA-512": 128}
    alg = rng.choice(list(lengths))
    return _finish(f"How many hexadecimal characters does a {alg} digest have?", lengths[alg],
                   [32, 40, 48, 64, 128, 256], f"{alg} produces a {lengths[alg] * 4}-bit digest, which is {lengths[alg]} hex characters.",
                   rng)


PORTS = [(22, "SSH"), (23, "Telnet"), (25, "SMTP"), (53, "DNS"), (80, "HTTP"), (110, "POP3"), (143, "IMAP"),
         (443, "HTTPS"), (445, "SMB"), (3306, "MySQL"), (3389, "RDP"), (5432, "PostgreSQL")]


def gen_port(rng):
    port, svc = rng.choice(PORTS)
    return _finish(f"Which service normally listens on TCP port {port}?", svc,
                   [s for _, s in rng.sample(PORTS, len(PORTS)) if s != svc],
                   f"TCP port {port} is the standard port for {svc}.", rng)


def gen_cvss(rng):
    score = round(rng.uniform(0.0, 10.0), 1)
    band = ("None" if score == 0 else "Low" if score < 4 else "Medium" if score < 7
            else "High" if score < 9 else "Critical")
    return _finish(f"A CVSS base score of {score} is rated as which severity?", band,
                   ["None", "Low", "Medium", "High", "Critical"],
                   "CVSS v3 bands: 0 None, 0.1-3.9 Low, 4.0-6.9 Medium, 7.0-8.9 High, 9.0-10.0 Critical.", rng)


OSI = [("Physical", "cables and signals"), ("Data Link", "MAC addresses and frames"), ("Network", "IP addressing and routing"),
       ("Transport", "TCP and UDP ports"), ("Session", "session setup and tear-down"),
       ("Presentation", "encryption and data format"), ("Application", "HTTP and DNS requests")]


def gen_osi(rng):
    layer, what = rng.choice(OSI)
    return _finish(f"At which OSI layer does {what} operate?", layer,
                   [name for name, _ in OSI if name != layer],
                   f"{what[0].upper() + what[1:]} belong to the {layer} layer.", rng)


EVENTS = [(4624, "Successful logon"), (4625, "Failed logon"), (4688, "Process creation"),
          (4672, "Special privileges assigned to a new logon"), (1102, "Audit log was cleared")]


def gen_event_id(rng):
    eid, meaning = rng.choice(EVENTS)
    return _finish(f"In Windows Security logs, what does event ID {eid} record?", meaning,
                   [m for _, m in EVENTS if m != meaning],
                   f"Event {eid} is: {meaning.lower()}.", rng)


GENERATORS = {
    "foundations": [gen_base64, gen_caesar, gen_hash_len],
    "networking": [gen_hosts, gen_network_addr, gen_cidr, gen_hex, gen_osi, gen_port],
    "defense": [gen_event_id, gen_port, gen_cvss, gen_osi],
    "pentest": [gen_cvss, gen_port, gen_hash_len, gen_hosts],
    "automation": [gen_base64, gen_hex, gen_caesar],
    "capstone": [gen_event_id, gen_cvss, gen_osi, gen_port],
}


def _shuffled_bank(bank, rng):
    """Bank questions with their option order shuffled, so the same question looks different each time."""
    out = []
    for item in bank:
        order = list(range(len(item["options"])))
        rng.shuffle(order)
        out.append({"question": item["question"], "options": [item["options"][i] for i in order],
                    "correct_index": order.index(item["correct_index"]), "explanation": item["explanation"]})
    return out


def build_session(module_slug, bank, rng=RNG):
    """Return QUESTIONS_PER_SESSION fresh questions for one learner's attempt."""
    bank_pick = rng.sample(_shuffled_bank(bank, rng), min(2, len(bank))) if bank else []
    generated = []
    pool = GENERATORS.get(module_slug, [gen_base64])
    seen = set()
    while len(bank_pick) + len(generated) < QUESTIONS_PER_SESSION:
        question = rng.choice(pool)(rng)
        key = question["question"]
        if key in seen or len(question["options"]) != 4:
            continue
        seen.add(key)
        generated.append(question)
    questions = bank_pick + generated
    rng.shuffle(questions)
    return questions[:QUESTIONS_PER_SESSION]


def fingerprint(questions):
    """A short, non-reversible label for a question set (used only for audit and tests)."""
    return hashlib.sha256("|".join(q["question"] for q in questions).encode()).hexdigest()[:12]
