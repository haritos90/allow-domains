#!/usr/bin/env python3
"""
Утилита для управления списками доменов и подсетей.

Источник правды: domains.csv (domain, category)
IP-подсети: Subnets/IPv4/ и Subnets/IPv6/ (генерируются get-subnets.py)

Команды:
  python convert.py build    — пересобрать все файлы из domains.csv
  python convert.py surge    — пересоздать *-surge.list файлы для Shadowrocket
  python convert.py minus    — пересоздать Minus/ файлы для сплит-тоннелей
  python convert.py subnets  — пересоздать Minus/ subnet-файлы (нужен Subnets/)
  python convert.py singbox  — пересоздать sing-box rule-set (.json + .srs рядом с .lst)
  python convert.py readme   — пересоздать схемы Podkop в README.md
  python convert.py all      — выполнить все (рекомендуется)
"""

import csv, ipaddress, itertools, os, sys, glob, json, shutil, subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOMAINS_CSV = os.path.join(BASE_DIR, "domains.csv")

CATEGORIES = [
    ("youtube",      "Categories/01-youtube"),
    ("discord",      "Categories/02-discord"),
    ("meta",         "Categories/03-meta"),
    ("telegram",     "Categories/04-telegram"),
    ("twitter",      "Categories/05-twitter"),
    ("google-ai",    "Categories/06-google-ai"),
    ("google-play",  "Categories/07-google-play"),
    ("google-meet",  "Categories/08-google-meet"),
    ("tiktok",       "Categories/09-tiktok"),
    ("hdrezka",      "Categories/10-hdrezka"),
    ("roblox",       "Categories/11-roblox"),
    ("openai",       "Categories/12-openai"),
    ("claude",       "Categories/13-claude"),
    ("hodca",        "Categories/14-hodca"),
    ("ru-ip-blocked","Categories/15-ru-ip-blocked"),
    ("news",         "Categories/16-news"),
    ("anime",        "Categories/17-anime"),
    ("adult",        "Categories/18-adult"),
    ("blocked",         "Categories/19-blocked"),
    ("russia-outside",  "Russia/russia-outside"),
    ("hosters-ip-blocked", "Categories/21-hosters-ip-blocked"),
    ("google",          "Categories/22-google"),
]
CATEGORY_PATH = {slug: path for slug, path in CATEGORIES}

# Категории, не входящие в russia-all и Minus-файлы
RUSSIA_ALL_EXCLUDE = {"russia-outside"}

# Категории, для которых генерируются subnet minus-файлы (slug, prefix, has_v6)
SUBNET_CATEGORIES = [
    ("discord",     "02-discord",     False),
    ("meta",        "03-meta",        True),
    ("telegram",    "04-telegram",    True),
    ("twitter",     "05-twitter",     True),
    ("google-meet", "08-google-meet", False),
    ("hodca",       "14-hodca",       True),
    ("zscaler",     "20-zscaler",     True),
]

# Без двух категорий: Minus2/<первая>/minus-NN-MM-*
MINUS2_DIR = "Minus2"

RAW_URL = "https://raw.githubusercontent.com/haritos90/allow-domains/main"
README_BEGIN = "<!-- schemes:begin -->"
README_END = "<!-- schemes:end -->"



def read_csv():
    with open(DOMAINS_CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_lst(path, domains):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".lst", "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(domains)) + "\n")


def build():
    rows = read_csv()
    by_cat = {}
    for r in rows:
        by_cat.setdefault(r["category"], []).append(r["domain"])

    for slug, path in CATEGORIES:
        domains = by_cat.get(slug, [])
        if not domains:
            continue
        full = os.path.join(BASE_DIR, path)
        write_lst(full, domains)
        print(f"[build] {path}.lst: {len(domains)}")

    all_domains = [r["domain"] for r in rows if r["category"] not in RUSSIA_ALL_EXCLUDE]
    write_lst(os.path.join(BASE_DIR, "Russia", "russia-all"), all_domains)
    print(f"[build] Russia/russia-all.lst: {len(all_domains)}")


def _is_ip_cidr(s):
    try:
        ipaddress.ip_network(s, strict=False)
        return True
    except ValueError:
        return False


def to_surge(lst_file, out_file):
    entries = []
    with open(lst_file, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                entries.append(line)
    if not entries:
        return 0
    with open(out_file, "w", encoding="utf-8") as f:
        for e in entries:
            if e.startswith("."):
                e = e[1:]
            if _is_ip_cidr(e):
                net = ipaddress.ip_network(e, strict=False)
                tag = "IP-CIDR6" if net.version == 6 else "IP-CIDR"
                f.write(f"{tag},{e}\n")
            else:
                f.write(f"DOMAIN-SUFFIX,{e}\n")
    return len(entries)


def generate_surge():
    skip = ["dnsmasq", "kvas", "mikrotik", "clashx", "outside-raw", "inside-raw"]
    lst_files = sorted(glob.glob(os.path.join(BASE_DIR, "**", "*.lst"), recursive=True))
    n = 0
    for lst in lst_files:
        if any(p in lst for p in skip) or "-surge" in lst:
            continue
        out = lst.replace(".lst", "-surge.list")
        count = to_surge(lst, out)
        print(f"[surge] {os.path.relpath(lst, BASE_DIR)} ({count})")
        n += 1
    print(f"[surge] Готово: {n} файлов")


def generate_minus():
    rows = read_csv()
    all_domains = set(r["domain"] for r in rows if r["category"] not in RUSSIA_ALL_EXCLUDE)
    by_cat = {}
    for r in rows:
        if r["category"] not in RUSSIA_ALL_EXCLUDE:
            by_cat.setdefault(r["category"], set()).add(r["domain"])

    minus_dir = os.path.join(BASE_DIR, "Minus")
    os.makedirs(minus_dir, exist_ok=True)

    for i, (slug, _) in enumerate(CATEGORIES, 1):
        if slug not in by_cat:
            continue
        remainder = all_domains - by_cat[slug]
        num = f"{i:02d}"
        path = os.path.join(minus_dir, f"minus-{num}-{slug}")
        write_lst(path, remainder)
        print(f"[minus] Minus/minus-{num}-{slug}.lst: {len(remainder)}")

    prefix = {slug: f"{i:02d}-{slug}" for i, (slug, _) in enumerate(CATEGORIES, 1)}
    pairs = list(itertools.combinations([s for s, _ in CATEGORIES if s in by_cat], 2))
    for a, b in pairs:
        remainder = all_domains - by_cat[a] - by_cat[b]
        write_lst(os.path.join(BASE_DIR, pair_name(prefix[a], prefix[b])), remainder)
    print(f"[minus2] {MINUS2_DIR}/: {len(pairs)} доменных списков")


def pair_name(a, b, suffix=""):
    """01-youtube, 06-google-ai → Minus2/01-youtube/minus-01-06-youtube-google-ai"""
    (na, sa), (nb, sb) = a.split("-", 1), b.split("-", 1)
    return f"{MINUS2_DIR}/{a}/minus-{na}-{nb}-{sa}-{sb}{suffix}"


def _read_subnet_lst(path):
    if not os.path.exists(path):
        return set()
    entries = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                entries.add(line)
    return entries


def generate_subnet_minus():
    subnets_dir = os.path.join(BASE_DIR, "Subnets")
    if not os.path.isdir(subnets_dir):
        print("[subnet-minus] Subnets/ не найден — сначала запустите get-subnets.py")
        return

    minus_dir = os.path.join(BASE_DIR, "Minus")
    os.makedirs(minus_dir, exist_ok=True)

    for version, v_suffix in [("IPv4", "v4"), ("IPv6", "v6")]:
        ver_dir = os.path.join(subnets_dir, version)
        if not os.path.isdir(ver_dir):
            continue

        all_entries = set()
        for _, prefix, has_v6 in SUBNET_CATEGORIES:
            if version == "IPv6" and not has_v6:
                continue
            all_entries |= _read_subnet_lst(os.path.join(ver_dir, f"{prefix}.lst"))

        if not all_entries:
            continue

        for _, prefix, has_v6 in SUBNET_CATEGORIES:
            if version == "IPv6" and not has_v6:
                continue
            cat_entries = _read_subnet_lst(os.path.join(ver_dir, f"{prefix}.lst"))
            if not cat_entries:
                continue
            remainder = all_entries - cat_entries
            out_path = os.path.join(minus_dir, f"minus-{prefix}-{v_suffix}")
            write_lst(out_path, remainder)
            print(f"[subnet-minus] Minus/minus-{prefix}-{v_suffix}.lst: {len(remainder)}")

        cats = []
        for _, prefix, has_v6 in SUBNET_CATEGORIES:
            if version == "IPv6" and not has_v6:
                continue
            entries = _read_subnet_lst(os.path.join(ver_dir, f"{prefix}.lst"))
            if entries:
                cats.append((prefix, entries))
        pairs = list(itertools.combinations(cats, 2))
        for (a, ea), (b, eb) in pairs:
            out_path = os.path.join(BASE_DIR, pair_name(a, b, f"-{v_suffix}"))
            write_lst(out_path, all_entries - ea - eb)
        print(f"[subnet-minus2] {MINUS2_DIR}/: {len(pairs)} списков {v_suffix}")


def _singbox_rules(lst_file):
    """Правила sing-box из .lst: domain_suffix для доменов, ip_cidr для подсетей."""
    domains, ips = [], []
    with open(lst_file, encoding="utf-8") as f:
        for line in f:
            e = line.strip()
            if not e or e.startswith("#"):
                continue
            if e.startswith("."):
                e = e[1:]
            (ips if _is_ip_cidr(e) else domains).append(e)
    rules = []
    if domains:
        rules.append({"domain_suffix": sorted(set(domains))})
    if ips:
        def _ip_key(c):
            net = ipaddress.ip_network(c, strict=False)
            return (net.version, int(net.network_address), net.prefixlen)
        rules.append({"ip_cidr": sorted(set(ips), key=_ip_key)})
    return rules


def to_singbox(lst_file, json_file, sb):
    """Рядом с .lst записать sing-box rule-set .json и, если доступен sing-box, .srs."""
    rules = _singbox_rules(lst_file)
    if not rules:
        return 0
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump({"version": 1, "rules": rules}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    if sb:
        subprocess.run(
            [sb, "rule-set", "compile", "--output",
             json_file.replace(".json", ".srs"), json_file],
            check=True,
        )
    return sum(len(v) for r in rules for v in r.values())


def generate_singbox():
    skip = ["dnsmasq", "kvas", "mikrotik", "clashx", "outside-raw", "inside-raw"]
    sb = shutil.which("sing-box")
    if not sb:
        print("[singbox] sing-box не найден в PATH — только .json, без .srs")
    lst_files = sorted(glob.glob(os.path.join(BASE_DIR, "**", "*.lst"), recursive=True))
    n = 0
    for lst in lst_files:
        if any(p in lst for p in skip) or "-surge" in lst:
            continue
        # Minus2 без .srs: бинарники раздувают git
        minus2 = os.path.relpath(lst, BASE_DIR).startswith(MINUS2_DIR + os.sep)
        to_singbox(lst, lst.replace(".lst", ".json"), None if minus2 else sb)
        n += 1
    print(f"[singbox] Готово: {n} rule-set" + (" (.json + .srs)" if sb else " (.json)"))


def minus_chunks():
    """Категории для схем Podkop: что у каждой есть."""
    subnets = {prefix: has_v6 for _, prefix, has_v6 in SUBNET_CATEGORIES}
    domains = {f"{i:02d}-{slug}" for i, (slug, _) in enumerate(CATEGORIES, 1)
               if slug not in RUSSIA_ALL_EXCLUDE}

    def has(path):
        return bool(_read_subnet_lst(os.path.join(BASE_DIR, path)))

    return [{
        "prefix": p,
        "domains": p in domains,
        "v4": p in subnets and has(f"Subnets/IPv4/{p}.lst"),
        "v6": subnets.get(p, False) and has(f"Subnets/IPv6/{p}.lst"),
    } for p in sorted(domains | set(subnets))]


def _scheme_table(sel, missing):
    """Секции Podkop: main + выбранные категории."""
    def main_list(kind, suffix, fallback):
        cs = [c["prefix"] for c in sel if c[kind]]
        if not cs:
            return fallback
        if len(cs) == 1:
            return f"Minus/minus-{cs[0]}{suffix}.lst"
        return pair_name(*cs, suffix) + ".lst"

    rows = [("main",
             main_list("domains", "", "Russia/russia-all.lst"),
             main_list("v4", "-v4", "Subnets/IPv4/all.lst"),
             main_list("v6", "-v6", "Subnets/IPv6/all.lst"))]
    for c in sel:
        p = c["prefix"]
        rows.append((p.replace("-", " ", 1),
                     f"Categories/{p}.lst" if c["domains"] else None,
                     f"Subnets/IPv4/{p}.lst" if c["v4"] else None,
                     f"Subnets/IPv6/{p}.lst" if c["v6"] else None))

    def link(path):
        if not path:
            return "—"
        if not os.path.exists(os.path.join(BASE_DIR, path)):
            missing.add(path)
        return f"[{os.path.basename(path)}]({RAW_URL}/{path})"

    lines = ["| Секция | Remote Domain Lists | Remote Subnet Lists (IPv4) | Remote Subnet Lists (IPv6) |",
             "| --- | --- | --- | --- |"]
    lines += [f"| {name} | " + " | ".join(link(x) for x in paths) + " |"
              for name, *paths in rows]
    return "\n".join(lines)


def _details(summary, body):
    return f"<details>\n<summary>{summary}</summary>\n\n{body}\n\n</details>"


def generate_readme():
    chunks = minus_chunks()
    missing = set()
    label = lambda c: c["prefix"].replace("-", " ", 1)

    one = "\n\n".join(_details(label(c), _scheme_table([c], missing)) for c in chunks)
    two = "\n\n".join(
        _details(label(a), "\n\n".join(
            _details(f"{label(a)} + {label(b)}", _scheme_table([a, b], missing))
            for b in chunks[i + 1:]))
        for i, a in enumerate(chunks[:-1]))
    block = "\n\n".join([
        _details("<b>Одна секция — всё сразу</b>", _scheme_table([], missing)),
        _details("<b>Две секции — одна категория отдельно</b>", one),
        _details("<b>Три секции — две категории отдельно</b> "
                 "(первой выбрать категорию с меньшим номером)", two),
    ])
    if missing:
        sys.exit("[readme] нет файлов: " + ", ".join(sorted(missing)))

    path = os.path.join(BASE_DIR, "README.md")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    head, rest = text.split(README_BEGIN, 1)
    _, tail = rest.split(README_END, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{head}{README_BEGIN}\n\n{block}\n\n{README_END}{tail}")
    print(f"[readme] README.md: схемы для {len(chunks)} категорий")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd == "build":
        build()
    elif cmd == "surge":
        generate_surge()
    elif cmd == "minus":
        generate_minus()
    elif cmd == "subnets":
        generate_subnet_minus()
    elif cmd == "singbox":
        generate_singbox()
    elif cmd == "readme":
        generate_readme()
    elif cmd == "all":
        build(); print()
        generate_minus(); print()
        generate_subnet_minus(); print()
        generate_surge(); print()
        generate_singbox(); print()
        generate_readme()
    else:
        print(__doc__)
