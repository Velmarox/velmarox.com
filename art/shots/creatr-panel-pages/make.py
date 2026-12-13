# Writes the mockup pages for the "CREATR: every list gets its own page" post (CREATR v1.17.0, made-up names).
# Labels and text are CREATR's own, from Creatr/Dashboard.js (controls, PAGES/listPage, modControls).
# Then run render.ps1 to turn them into PNGs in out/.
HEAD = '''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="discord.css"><style>body{height:%dpx}</style>
<div class="top"><span>🔊</span><span class="room">Mara's Room</span><span class="sub">side chat</span></div>
<div class="msg"><img class="ava bot" src="creatr.svg"><div class="body">
<div class="who"><b>CREATR</b><span class="app">APP</span><span class="time">Today at 9:41 PM</span></div>
'''
END = '''<div class="only">👁️ Only you can see this • <a>Dismiss message</a></div>
</div></div>'''
NONE = '<i class="none">nobody</i>'


def M(n):
    return f'<span class="m">@{n}</span>'


def tag(n, text, left, top):
    return f'<span class="tag" style="left:{left}px;top:{top}px"><span class="n">{n}</span>{text}</span>'


def b(label, hl, cls=''):
    return f'<span class="btn{cls}{" hl" if label in hl else ""}">{label}</span>'


def owner_panel(hl, tagtext, tagleft, permitted=NONE, blocked=NONE):
    return (HEAD % 640 + f'''<div class="embed"><h3>⚙️ Mara's Room</h3><div class="grid">
<div class="f"><b>Access</b>🔓 Open</div><div class="f"><b>Visibility</b>👁️ Visible</div><div class="f"><b>Side chat</b>💬 Everyone</div>
<div class="f"><b>User limit</b>None</div><div class="f"><b>Bitrate</b>64 kbps</div><div class="f"><b>Owner</b>{M("Mara")}</div>
<div class="f wide"><b>Mods</b>{M("Jules")}</div>
<div class="f wide"><b>Permitted</b>{permitted}</div>
<div class="f wide"><b>Blocked</b>{blocked}</div>
<div class="f wide"><b>Hidden from</b>{NONE}</div>
<div class="f wide"><b>Greeting</b>Off</div></div>
<div class="foot">Saved automatically. Your next room starts with these settings.</div></div>
<div class="row">{b("🔒 Lock", hl)}{b("🙈 Hide", hl)}{b("🤐 Lock chat", hl)}{b("✏️ Rename", hl)}{b("👥 Limit", hl)}</div>
<div class="row">{b("🎚️ Bitrate", hl)}{b("👢 Kick", hl)}{b("📝 Greeting", hl)}{b("🔁 Transfer", hl)}{b("♻️ Reset", hl, " no")}</div>
<div class="row">{b("🛡️ Mods", hl)}{b("✅ Permitted", hl)}{b("⛔ Blocked", hl)}{b("🙈 Hidden from", hl)}{tag(1, tagtext, tagleft, -1)}</div>''' + END)


OWNER_FOOT = 'Putting someone here takes them off the other lists.'
MOD_FOOT = ("Putting someone here takes them off the other list. The owner's mods, and anyone the owner hid the room "
            "from, are the owner's call.")


def list_page(height, title, text, who, color, tagtext, foot=OWNER_FOOT, n=2, back_hl=False):
    sel, back = ('sel', 'btn hl') if back_hl else ('sel hl', 'btn')
    return (HEAD % height + f'''<div class="embed"><h3>{title}</h3><p>{text}</p><p><b style="color:#f2f3f5">Now:</b> {M(who)}</p>
<div class="foot">{foot}</div></div>
<div class="{sel}"><span class="chip"><span class="dot" style="background:{color}"></span>{who}</span></div>
<div class="row"><span class="{back}">◀️ Back to settings</span>{tag(n, tagtext, 220, -1)}</div>''' + END)


PERMITTED = 'These people can always join, even while the room is locked, and can talk in its chat when the chat is locked.'
BLOCKED = ("These people can see the room but can never join it. Anyone here who's in the room gets disconnected, "
           "and gets a message saying they were blocked and how to make their own room.")

files = {
    'owner-panel': owner_panel(['✅ Permitted', '⛔ Blocked'], 'Own pages now', 470),
    'permitted-page': list_page(370, "✅ Permitted: Mara's Room", PERMITTED, 'Kit', '#3ba55c', 'Pick who can always join'),
    'blocked-page': list_page(392, "⛔ Blocked: Mara's Room", BLOCKED, 'Dex', '#ed4245', 'Pick who can never join'),
    'mod-panel': HEAD % 400 + f'''<div class="embed"><h3>🛡️ Mara's Room</h3><p>You're a mod of this room. You can kick people and
change who's permitted or blocked. Everything else is up to {M("Mara")}.</p>
<div class="grid"><div class="f"><b>Owner</b>{M("Mara")}</div><div class="f"><b>Mods</b>{M("Jules")}</div><div></div>
<div class="f wide"><b>Permitted</b>{M("Kit")}</div><div class="f wide"><b>Blocked</b>{M("Dex")}</div></div></div>
<div class="row"><span class="btn hl">👢 Kick</span><span class="btn hl">✅ Permitted</span><span class="btn hl">⛔ Blocked</span>{tag(3, "What Jules sees", 335, -1)}</div>''' + END,
    'mod-blocked-page': list_page(410, "⛔ Blocked: Mara's Room", BLOCKED, 'Dex', '#ed4245', "Back goes to Jules's panel", MOD_FOOT, 4, True),
}
for name, html in files.items():
    with open(name + '.html', 'w', encoding='utf-8') as f:
        f.write(html)
print(', '.join(files))
