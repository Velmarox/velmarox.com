# Writes the mockup pages for the "CREATR: room mods and a Hidden from list" post (made-up names).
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


def owner_panel(hl, tagtext, mods=NONE):
    def b(label, cls=''):
        return f'<span class="btn{cls}{" hl" if label == hl else ""}">{label}</span>'
    return (HEAD % 728 + f'''<div class="embed"><h3>⚙️ Mara's Room</h3><div class="grid">
<div class="f"><b>Access</b>🔓 Open</div><div class="f"><b>Visibility</b>👁️ Visible</div><div class="f"><b>Side chat</b>💬 Everyone</div>
<div class="f"><b>User limit</b>None</div><div class="f"><b>Bitrate</b>64 kbps</div><div class="f"><b>Owner</b>{M("Mara")}</div>
<div class="f wide"><b>Mods</b>{mods}</div>
<div class="f wide"><b>Permitted</b>{NONE}</div>
<div class="f wide"><b>Blocked</b>{NONE}</div>
<div class="f wide"><b>Hidden from</b>{NONE}</div>
<div class="f wide"><b>Greeting</b>Off</div></div>
<div class="foot">Saved automatically. Your next room starts with these settings.</div></div>
<div class="row">{b("🔒 Lock")}{b("🙈 Hide")}{b("🤐 Lock chat")}{b("✏️ Rename")}{b("👥 Limit")}</div>
<div class="row">{b("🎚️ Bitrate")}{b("👢 Kick")}{b("📝 Greeting")}{b("🔁 Transfer")}{b("♻️ Reset", " no")}</div>
<div class="sel">✅ Permitted: who can always join</div>
<div class="sel">⛔ Blocked: who can never join</div>
<div class="row">{b("🛡️ Mods")}{b("🙈 Hidden from")}{tag(1, tagtext, 250, -1)}</div>''' + END)


def list_page(height, title, text, who, color, tagtext):
    return (HEAD % height + f'''<div class="embed"><h3>{title}</h3><p>{text}</p><p><b style="color:#f2f3f5">Now:</b> {M(who)}</p>
<div class="foot">Putting someone here takes them off Permitted, Blocked and the other lists.</div></div>
<div class="sel hl"><span class="chip"><span class="dot" style="background:{color}"></span>{who}</span></div>
<div class="row"><span class="btn">◀️ Back to settings</span>{tag(2, tagtext, 220, -1)}</div>''' + END)


files = {
    'owner-panel': owner_panel('🛡️ Mods', 'Press Mods'),
    'mods-page': list_page(392, "🛡️ Mods of Mara's Room",
        "Trusted people for this room. They can always get in, and they can <b>kick</b> people and change who is "
        "<b>permitted</b> or <b>blocked</b>. They can't rename the room, change its other settings, hide it from "
        "anyone, or touch you or the other mods.", 'Jules', '#3ba55c', 'Pick your mods'),
    'room-card': (HEAD % 318).replace('9:41', '9:40') + f'''<div class="embed"><h3>🎛️ Mara's Room</h3>
<p>Owner: {M("Mara")}<br>Mods: {M("Jules")}</p><p>Press <b>Room Settings</b> to open your controls. Only you see them,
and every change is saved for the next time you make a room. Mods can kick people and change who's permitted or blocked.</p></div>
<div class="row"><span class="btn pri hl">⚙️ Room Settings</span><span class="btn">👑 Claim</span>{tag(3, "Your mods press Room Settings", 265, -1)}</div>
</div></div>''',
    'mod-panel': HEAD % 512 + f'''<div class="embed"><h3>🛡️ Mara's Room</h3><p>You're a mod of this room. You can kick people and
change who's permitted or blocked. Everything else is up to {M("Mara")}.</p>
<div class="grid"><div class="f"><b>Owner</b>{M("Mara")}</div><div class="f"><b>Mods</b>{M("Jules")}</div><div></div>
<div class="f wide"><b>Permitted</b>{NONE}</div><div class="f wide"><b>Blocked</b>{NONE}</div></div></div>
<div class="row"><span class="btn hl">👢 Kick</span>{tag(4, "What Jules sees: kick, permit, block", 105, -1)}</div>
<div class="sel">✅ Permitted: who can always join</div>
<div class="sel">⛔ Blocked: who can never join</div>''' + END,
    'owner-hidden': owner_panel('🙈 Hidden from', 'Press Hidden from', mods=M('Jules')),
    'hidden-page': list_page(378, "🙈 Hidden from: Mara's Room",
        "These people can't see this room in the channel list at all, so they can't join it either. Anyone here "
        "who's in the room gets disconnected, without a message. Mods can't see or change this list.",
        'Rook', '#eb459e', "Pick who can't see it"),
}
for name, html in files.items():
    with open(name + '.html', 'w', encoding='utf-8') as f:
        f.write(html)
print(', '.join(files))
