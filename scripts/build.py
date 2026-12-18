"""Builds index.html from the JSON files in data/.

Run from the repo root:  python3 scripts/build.py
The data files are made by the GitHub/Vercel analysis (see data/*.json "meta").
"""
import html
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda name: json.load(open(os.path.join(ROOT, 'data', name + '.json')))['rows']
e = lambda s: html.escape(str(s), quote=True)

repos, skills, langs, activity = D('repos'), D('skills'), D('languages'), D('activity')
by = {r['repo']: r for r in repos}

SITE_URL = 'https://thoriso-moteane.vercel.app'
UPDATED = '18 Dec 2026'
FEATURED = ['jhcs-website', 'JanHofmeyerAdmin', 'Azure-functions-eRealtimeSystem',
            'international-payment-system', 'seedfundconnect-loan-calculator']
GALLERY = ['tsitsi-Security-Systems-Tumisang', 'MoteaneWebsite', 'Sequence-Branding-website']
SHOTS = {
    'jhcs-website': ('assets/img/jhcs-hero.jpg', 872, 512, 'Hero of the live JHCS website: Hope, Dignity & Care for Our Communities'),
    'tsitsi-Security-Systems-Tumisang': ('assets/img/tsitsi-hero.jpg', 800, 400, 'Hero of the Tsitsi Security Systems site: Safeguarding the Platinum Belt'),
    'MoteaneWebsite': ('assets/img/moteane-hero.jpg', 800, 400, 'Hero of the Moteane Engineering & Technology site: Architecting the Future of Small Business IT'),
    'Sequence-Branding-website': ('assets/img/sequence-hero.jpg', 800, 400, 'Hero of the Sequence Branding site: the Sequence Branding wordmark'),
}
LANG = {'C#': '#178600', 'Razor': '#512be4', 'TypeScript': '#3178c6', 'JavaScript': '#f1e05a', 'CSS': '#663399',
        'HTML': '#e34c26', 'Python': '#3572A5', 'YAML': '#cb171e', 'SQL': '#e38c00'}
AREAS = ['Cloud', 'Frameworks', 'Languages', 'Data', 'Security', 'DevOps & quality']
AREA_NAMES = {'Languages': 'Core languages'}
FILTERS = [('', 'All'), ('Real-world sites & tools', 'Real-world'), ('Azure cloud', 'Azure'), ('Full-stack apps', 'Full-stack')]
SKIP_TAGS = {'HTML & CSS', 'JavaScript', 'TypeScript', 'C# / .NET 8', 'Python', 'SQL'}


# ---------- from Thoriso's CV (Dec 2026). Phone, ID and student numbers deliberately left out.
CONTACT = {
    'email': 'thorisomoteane@gmail.com',
    'linkedin': 'https://www.linkedin.com/in/thoriso-moteane',
    'learn': 'https://learn.microsoft.com/en-us/users/thorisomoteane-0745',
    'location': 'Midrand, Gauteng',
}
EXPERIENCE = [
    {'org': 'Rhiza Holdings', 'place': 'Johannesburg', 'roles': [('IT Coordinator', 'Jun 2026 – Present')],
     'points': ['Own the group Microsoft 365 tenant end to end: Exchange Online, SharePoint, Teams, Entra ID, Intune and Defender.',
                'Rolled out MFA across the tenant, where it had been off for almost all users, and locked down third-party and AI app access with Entra ID.',
                'Wrote a 20-policy information security framework (access control, POPIA, BYOD, incident response) and built IT ticketing on SharePoint and Power Automate.',
                'Report IT risk, cybersecurity and business continuity to the executive committee.']},
    {'org': 'Jurumani Solutions', 'place': 'Midrand', 'roles': [
        ('Officer: IT Systems Support Engineer', 'May 2025 – May 2026'),
        ('Administrator: IT Systems Support', 'Aug 2022 – May 2025'),
        ('IT Learnership', 'Aug 2021 – Aug 2022')],
     'points': ['Administered Azure, Entra ID and Microsoft 365 for 600+ users.',
                'Led the migration of every end-user device to Microsoft Intune.',
                'Designed and installed an on-premises Nutanix cluster for GitHub Actions and UiPath workloads.',
                'Led Level 2/3 support, automated admin work with PowerShell and mentored junior staff.']},
]
CERTS = [
    ('Azure Solutions Architect Expert', 'AZ-305', 'Expert', 'Active until Oct 2027'),
    ('Azure Administrator Associate', 'AZ-104', 'Associate', 'Active until Jul 2027'),
    ('Azure Fundamentals', 'AZ-900', 'Fundamentals', 'Earned Feb 2023'),
]
EDUCATION = [
    ('Advanced Diploma in Application Development', 'NQF 7 · with distinction', 'The IIE', '2025'),
    ('National Certificate: Business Analysis', 'NQF 6', 'MICT SETA', '2024'),
    ('National Certificate: Business Analysis Support Practice', 'NQF 5', 'MICT SETA', '2023'),
    ('Diploma in IT in Software Development', '', 'The IIE', '2020'),
]


def month(m):  # '2025-09' -> 'Sep 2025'
    y, mo = map(int, m[:7].split('-'))
    return date(y, mo, 1).strftime('%b %Y')


def short_month(m):
    y, mo = map(int, m[:7].split('-'))
    return date(y, mo, 1).strftime("%b '%y")


def svg(paths):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'


ICON = {
    'repo': svg('<path d="M10 2v8l3-3 3 3V2"/><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/>'),
    'arrow': svg('<path d="M7 7h10v10"/><path d="M7 17 17 7"/>'),
    'code': svg('<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>'),
    'globe': svg('<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>'),
    'pin': svg('<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>'),
    'mail': svg('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'),
    'linkedin': svg('<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>'),
    'award': svg('<path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/>'),
    'check': svg('<path d="M20 6 9 17l-5-5"/>'),
    'github': svg('<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>'),
}

# ---------- numbers
total_lines = sum(r['lines'] for r in repos)
total_commits = sum(r['commits'] for r in repos)
live_count = sum(1 for r in repos if r['status'] == 'live')
real_world = sum(1 for r in repos if r['group'] == 'Real-world sites & tools')
first_month = month(activity[0]['month'])
lang_total = sum(l['lines'] for l in langs)


def featured_card(r):
    live, preview = r['live'], r['preview']
    shot = SHOTS.get(r['repo'])
    badge = '<span class="badge badge-live">Live</span>' if live else (
        f'<span class="badge badge-secondary">Built for {e(r["built_for"])}</span>' if r['built_for'] else '')
    tags = [f'<span class="badge badge-outline">{e(r["group"])}</span>']
    tags += [f'<span class="badge badge-secondary">{e(s.split(" (")[0])}</span>'
             for s in r['skills'].split('; ') if s and s not in SKIP_TAGS][:3]
    link = live or preview
    end = (f'<a class="push" href="{e(link)}" target="_blank" rel="noopener">{"Visit" if live else "Preview"}{ICON["arrow"]}</a>'
           if link else f'<span class="push">{month(r["last_commit"])}</span>')
    body = f'''<div class="pin-top"><h3 class="pin-title">{ICON["repo"]}<a href="{e(r["github"])}" target="_blank" rel="noopener">{e(r["project"])}</a></h3>{badge}</div>
        <p class="pin-desc">{e(r["summary"])}</p>
        <div class="pin-tags">{"".join(tags)}</div>
        <div class="pin-foot"><span><i class="ldot" style="background:{LANG.get(r["main_language"], "var(--muted-foreground)")}"></i>{e(r["main_language"])}</span><span><strong class="num">{r["lines"]:,}</strong> lines</span><span><strong class="num">{r["commits"]}</strong> commits</span>{end}</div>'''
    if shot:
        src, w, hgt, alt = shot
        return f'''<li class="is-feature"><article class="card pin has-shot"><div class="pin-body">{body}</div>
        <figure class="pin-shot"><img src="{src}" alt="{e(alt)}" width="{w}" height="{hgt}" loading="lazy"></figure></article></li>'''
    return f'<li><article class="card pin">{body}</article></li>'


def site_card(r):
    src, w, hgt, alt = SHOTS[r['repo']]
    url = r['live']
    return f'''<li><article class="card site">
      <figure class="site-shot"><img src="{src}" alt="{e(alt)}" width="{w}" height="{hgt}" loading="lazy"></figure>
      <div class="site-body">
        <div class="site-top"><h3 class="site-title"><a href="{e(url)}" target="_blank" rel="noopener">{e(r["project"])}</a></h3><span class="badge badge-live">Live</span></div>
        <div class="site-url mono">{e(url.split("://", 1)[1])}</div>
        <p class="site-desc">{e(r["summary"])}</p>
        <div class="site-meta"><span><strong class="num">{r["vercel_deploys"]}</strong> production deploys</span><span>Updated {month(r["last_commit"])}</span></div>
      </div></article></li>'''


def skill_rows():
    out, last = [], None
    mx = max(s['projects'] for s in skills)
    for s in sorted(skills, key=lambda s: (AREAS.index(s['area']), -s['projects'], s['skill'])):
        if s['area'] != last:
            out.append(f'<div class="bl-area">{e(AREA_NAMES.get(s["area"], s["area"]))}</div>')
            last = s['area']
        n = s['projects']
        label = s['skill'].split(' (')[0]
        out.append(f'''<div class="bl-row" role="listitem" tabindex="0" data-tip-title="{e(s["skill"])}" data-tip-body="{e(s["used_in"])}" aria-label="{e(s["skill"])}: {n} project{"s" if n != 1 else ""}, {e(s["used_in"])}">
          <div class="bl-track"><div class="bl-fill" style="--w:{n / mx * 100:.1f}%"></div><div class="bl-label">{e(label)}</div></div><span class="bl-val num">{n}</span></div>''')
    return '\n'.join(out)


def lang_block():
    segs = ''.join(f'<i style="background:{LANG.get(l["language"])};flex:{l["lines"]}"></i>' for l in langs)
    aria = ', '.join(f'{l["language"]} {l["lines"] / lang_total * 100:.1f}%' for l in langs)
    items = ''.join(f'''<li><i class="ldot" style="background:{LANG.get(l["language"])}"></i><div><div class="lname">{e(l["language"])}</div><div class="lmeta"><span class="num">{l["lines"]:,}</span> lines · {l["projects"]} project{"s" if l["projects"] != 1 else ""}</div></div><span class="lpct num">{l["lines"] / lang_total * 100:.1f}%</span></li>'''
                    for l in langs)
    return f'<div class="langbar" role="img" aria-label="Share of lines by language: {e(aria)}">{segs}</div><ul class="langlist">{items}</ul>'


def activity_chart():
    mx = max(a['commits'] for a in activity)
    cols, labels = [], []
    for i, a in enumerate(activity):
        c = a['commits']
        cls = ' is-max' if c == mx else ''
        v = f'<span class="v num">{c}</span>' if c else ''
        cols.append(f'<div class="col{cls}" data-tip-title="{month(a["month"])}" data-tip-body="{c} commit{"s" if c != 1 else ""}"><div class="bar" style="--h:{c / mx * 100:.1f}%">{v}</div></div>')
        lab = short_month(a['month']) if i % 3 == 0 else ''
        labels.append(f'<span class="{"l6" if i % 6 == 0 else ""}">{lab}</span>')
    aria = ', '.join(f'{month(a["month"])} {a["commits"]}' for a in activity)
    return f'''<div class="chart" role="img" aria-label="Commits per month: {e(aria)}" style="--n:{len(activity)}">
      <div class="bars">{"".join(cols)}</div><div class="bar-labels" aria-hidden="true">{"".join(labels)}</div></div>'''


def experience_block():
    out = []
    for job in EXPERIENCE:
        roles = ''.join(f'<li><span class="xp-role">{e(r)}</span><span class="xp-date">{e(d)}</span></li>' for r, d in job['roles'])
        pts = ''.join(f'<li>{ICON["check"]}<span>{e(t)}</span></li>' for t in job['points'])
        out.append(f'''<article class="xp">
          <h3 class="xp-org">{e(job["org"])} <span>· {e(job["place"])}</span></h3>
          <ul class="xp-roles">{roles}</ul>
          <ul class="xp-points">{pts}</ul>
        </article>''')
    return '\n'.join(out)


def certs_block():
    items = ''.join(f'''<li class="cert"><span class="cert-icon">{ICON["award"]}</span><div><div class="cert-name">{e(n)}</div>
        <div class="cert-meta"><span class="badge badge-secondary">{e(code)}</span><span>{e(note)}</span></div></div></li>''' for n, code, lvl, note in CERTS)
    return f'''<ul class="certs">{items}</ul>
      <a class="btn btn-sm btn-outline verify" href="{CONTACT["learn"]}" target="_blank" rel="noopener">Verify on Microsoft Learn{ICON["arrow"]}</a>'''


def education_block():
    return '<ul class="edu">' + ''.join(
        f'''<li><div class="edu-name">{e(n)}</div><div class="edu-meta">{e(i)}{(" · " + e(lvl)) if lvl else ""} · {e(y)}</div></li>'''
        for n, lvl, i, y in EDUCATION) + '</ul>'


def table_rows():
    out = []
    for r in repos:
        links = []
        if r['preview'] and not r['live']:
            links.append(f'<a class="btn btn-sm btn-ghost" href="{e(r["preview"])}" target="_blank" rel="noopener" aria-label="Preview: {e(r["project"])}">{ICON["globe"]}<span class="lbl">Preview</span></a>')
        if r['live']:
            links.append(f'<a class="btn btn-sm btn-ghost" href="{e(r["live"])}" target="_blank" rel="noopener" aria-label="Live site: {e(r["project"])}">{ICON["globe"]}<span class="lbl">Live</span></a>')
        links.append(f'<a class="btn btn-sm btn-ghost" href="{e(r["github"])}" target="_blank" rel="noopener" aria-label="Code: {e(r["project"])}">{ICON["code"]}<span class="lbl">Code</span></a>')
        out.append(f'''<tr data-group="{e(r["group"])}"><td><div class="t-name">{e(r["project"])}</div><div class="t-sum">{e(r["summary"])}</div></td>
          <td class="hide-sm"><span class="t-lang"><i class="ldot" style="background:{LANG.get(r["main_language"], "var(--muted-foreground)")}"></i>{e(r["main_language"])}</span></td>
          <td class="r num">{r["lines"]:,}</td><td class="r num hide-sm">{r["commits"]}</td><td class="t-date hide-sm">{month(r["last_commit"])}</td>
          <td class="r"><div class="t-links">{"".join(links)}</div></td></tr>''')
    return '\n'.join(out)


desc = (f'Azure Solutions Architect Expert and Microsoft 365 administrator in Midrand, South Africa. {len(repos)} projects and '
        f'{total_lines:,} lines of code: Azure cloud systems, secure full-stack apps and {live_count} live sites on Vercel.')
ROLE = 'Azure Solutions Architect Expert · Microsoft 365 administrator · .NET developer'
filters = ''.join(f'<button class="tab ftab" type="button" data-group="{e(g)}" aria-pressed="{"true" if not g else "false"}">{e(n)}</button>' for g, n in FILTERS)

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thoriso Moteane — Azure, Microsoft 365 &amp; .NET</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#f7f8f8">
<link rel="canonical" href="{SITE_URL}/">
<meta property="og:type" content="website">
<meta property="og:title" content="Thoriso Moteane — Azure, Microsoft 365 &amp; .NET">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{SITE_URL}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
<main class="ui">
  <header class="hero" id="intro">
    <div class="avatar" aria-hidden="true">TM</div>
    <div class="hero-body">
      <h1>Thoriso Moteane</h1>
      <p class="hero-role">{e(ROLE)}</p>
      <div class="hero-meta"><span>{ICON["pin"]}{e(CONTACT["location"])}, South Africa</span><span class="avail"><i></i>Open to remote, part-time project work</span></div>
      <div class="hero-actions">
        <a class="btn btn-primary" href="mailto:{CONTACT["email"]}">{ICON["mail"]}Email me</a>
        <a class="btn btn-outline" href="{CONTACT["linkedin"]}" target="_blank" rel="noopener">{ICON["linkedin"]}LinkedIn</a>
        <a class="btn btn-outline" href="https://github.com/thorisomoteane" target="_blank" rel="noopener">{ICON["github"]}GitHub</a>
      </div>
    </div>
  </header>

  <section class="sec" id="featured">
    <div class="sec-head"><div><h2>Featured work</h2><p>The five projects I'd show an employer first.</p></div></div>
    <ul class="pins" role="list">{"".join(featured_card(by[k]) for k in FEATURED if k in by)}</ul>
  </section>

  <section class="sec" id="sites">
    <div class="sec-head"><div><h2>Live client sites</h2><p>More sites I've built and deployed on Vercel, running in production now.</p></div></div>
    <ul class="sites" role="list">{"".join(site_card(by[k]) for k in GALLERY if k in by)}</ul>
  </section>

  <section class="sec" id="experience">
    <div class="sec-head"><div><h2>Experience</h2><p>5+ years in IT, 4+ administering Microsoft 365 tenants.</p></div></div>
    <div class="split">
      <div class="card"><div class="card-content xp-list">{experience_block()}</div></div>
      <div class="stack">
        <div class="card"><div class="card-header"><h3 class="card-title">Microsoft certifications</h3></div><div class="card-content">{certs_block()}</div></div>
        <div class="card"><div class="card-header"><h3 class="card-title">Education</h3></div><div class="card-content">{education_block()}</div></div>
      </div>
    </div>
  </section>

  <section class="bento" id="overview" aria-label="Overview">
    <article class="card readme" id="about">
      <p class="readme-path mono">thorisomoteane / <b>README.md</b></p>
      <p>Hi, I'm Thoriso. By day I'm IT Coordinator at Rhiza Holdings, running a Microsoft 365 tenant end to end. I'm a certified Azure Solutions Architect Expert with 5+ years in IT, and I hold an Advanced Diploma in Application Development, with distinction.</p>
      <p>I also build event-driven Azure systems, secure full-stack apps and live sites for real organisations, like the <a href="https://jhcs-website.vercel.app" target="_blank" rel="noopener">JHCS website</a> for a local NPO. <span class="num">{live_count}</span> of my sites are live on Vercel. The numbers below are measured from <a href="https://github.com/thorisomoteane" target="_blank" rel="noopener">my GitHub repos</a>.</p>
    </article>
    <div class="card tile"><p class="stat-value num">{len(repos)}</p><p class="stat-label">projects on GitHub</p></div>
    <div class="card tile"><p class="stat-value num">{total_lines:,}</p><p class="stat-label">lines of code written by me</p></div>
    <div class="card tile"><p class="stat-value num">{real_world}</p><p class="stat-label">built for real organisations</p></div>
    <div class="card tile"><p class="stat-value num">{live_count}</p><p class="stat-label">sites live on Vercel</p></div>
    <div class="card wide" id="activity">
      <div class="card-header"><h2 class="act-title"><span class="num">{total_commits}</span> commits since {first_month}</h2><p class="card-desc">Per month, across all projects</p></div>
      <div class="card-content">{activity_chart()}</div>
    </div>
  </section>

  <section class="sec" id="skills">
    <div class="sec-head"><div><h2>Skills</h2><p>Found in the code itself — packages, frameworks and file types — not self-rated.</p></div></div>
    <div class="split">
      <div class="card">
        <div class="card-header"><h3 class="card-title">By area</h3><p class="card-desc">Number of projects that use each skill</p></div>
        <div class="card-content"><div class="barlist" role="list" aria-label="Skills and how many projects use each">{skill_rows()}</div></div>
      </div>
      <div class="card">
        <div class="card-header"><h3 class="card-title">Languages</h3><p class="card-desc">Share of lines written</p></div>
        <div class="card-content lang-wrap">{lang_block()}</div>
      </div>
    </div>
  </section>

  <section class="sec" id="projects">
    <div class="sec-head">
      <div><h2>All projects</h2><p>Newest first.</p></div>
      <div class="tabs-list" role="group" aria-label="Filter projects by group">{filters}</div>
    </div>
    <div class="card tbl-wrap">
      <table class="tbl" aria-label="All projects">
        <thead><tr><th>Project</th><th class="hide-sm">Language</th><th class="r">Lines</th><th class="r hide-sm">Commits</th><th class="hide-sm">Updated</th><th class="r"><span class="sr">Links</span></th></tr></thead>
        <tbody>{table_rows()}</tbody>
      </table>
    </div>
    <details class="notes" id="notes">
      <summary>How these numbers are counted</summary>
      <ul>
        <li>Lines of code are non-blank lines in source files I wrote. Installed packages, build output, database migrations, minified files and lock files are not counted.</li>
        <li>A language counts toward a project only with 20+ lines in it, so the few lines of template JavaScript in a new ASP.NET project don't count.</li>
        <li>Not shown: four empty repos, an empty placeholder, an unchanged starter template, a saved copy of a public sample report, and one fork.</li>
        <li>Live addresses and deploy counts come from my Vercel account.</li>
      </ul>
    </details>
  </section>

  <section class="card contact" id="contact">
    <div>
      <h2>Let's work together</h2>
      <p>I'm open to remote, part-time and project work in Microsoft 365 implementation and administration, Azure and .NET development. Available weekday evenings and weekends.</p>
    </div>
    <div class="contact-actions">
      <a class="btn btn-primary" href="mailto:{CONTACT["email"]}">{ICON["mail"]}{e(CONTACT["email"])}</a>
      <a class="btn btn-outline" href="{CONTACT["linkedin"]}" target="_blank" rel="noopener">{ICON["linkedin"]}LinkedIn</a>
    </div>
  </section>

  <footer class="foot">
    <span>© {date.today().year} Thoriso Moteane</span>
    <span>Numbers from GitHub and Vercel, updated {UPDATED}</span>
  </footer>
</main>
<script src="assets/app.js" defer></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w').write(page)
print('index.html', len(page), 'bytes;', len(repos), 'projects')
