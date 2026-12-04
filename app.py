from flask import Flask, render_template_string

app = Flask(__name__)

PSP_GAMES = [
    "God of War: Ghost of Sparta",
    "God of War: Chains of Olympus",
    "Grand Theft Auto: Vice City Stories",
    "Grand Theft Auto: Liberty City Stories",
    "Grand Theft Auto: Chinatown Wars",
    "Tekken 6",
    "Tekken: Dark Resurrection",
    "Need for Speed: Most Wanted 5-1-0",
    "Midnight Club: L.A. Remix",
    "Burnout Legends",
    "Gran Turismo PSP",
    "PES 2014",
    "FIFA 14",
    "FIFA Street 2",
    "Mortal Kombat: Unchained",
    "Dragon Ball Z: Shin Budokai 2",
    "Naruto Shippuden: Ultimate Ninja Impact",
    "Metal Gear Solid: Peace Walker",
    "Crisis Core: Final Fantasy VII",
    "Spider-Man 2",
]

PS2_GAMES = [
    "Grand Theft Auto: San Andreas",
    "Grand Theft Auto III",
    "Need for Speed: Most Wanted",
    "Need for Speed: Underground 2",
    "Need for Speed: Underground",
    "God of War II",
    "God of War",
    "Resident Evil 4",
    "Tekken 5",
    "Mortal Kombat: Shaolin Monks",
    "PES 2013",
    "FIFA 13",
    "FIFA Street 2",
    "Dragon Ball Z: Budokai Tenkaichi 3",
    "Naruto Shippuden: Ultimate Ninja 5",
    "Black",
    "Devil May Cry 3: Special Edition",
    "Shadow of the Colossus",
    "Burnout 3: Takedown",
    "Def Jam: Fight for NY",
]

PS1_GAMES = [
    "Crash Bandicoot: Warped",
    "Crash Team Racing (CTR)",
    "Crash Bandicoot 2: Cortex Strikes Back",
    "Tekken 3",
    "Gran Turismo 2",
    "Metal Gear Solid",
    "Resident Evil 2",
    "Resident Evil 3: Nemesis",
    "Silent Hill",
    "Castlevania: Symphony of the Night",
    "Final Fantasy VII",
    "Tony Hawk's Pro Skater 2",
    "Spyro the Dragon",
    "Need for Speed III: Hot Pursuit",
    "Mortal Kombat Trilogy",
    "Driver 2",
    "Grand Theft Auto 2",
    "Medal of Honor",
    "Tomb Raider II",
    "Twisted Metal 2",
]

WINDOWS_ISOS = [
    {
        "title": "Windows 10 ISO (Rəsmi Microsoft Səhifəsi)",
        "desc": "Microsoft-un rəsmi Disk Image (ISO) səhifəsi (32-bit / 64-bit seçimi; rəsmi dəstək 14 oktyabr 2025-də başa çatıb).",
        "url": "https://www.microsoft.com/en-us/software-download/windows10iso",
        "label": "Microsoft ISO Səhifəsi",
        "secondary_url": "https://www.google.com/search?q=Windows+10+ISO+download+site%3Amicrosoft.com",
        "secondary_label": "Axtarış",
    },
    {
        "title": "Windows 8.1 ISO (Arxiv və Məlumat)",
        "desc": "Microsoft-un köhnə 8.1 ISO nüsxələri ilə bağlı qorunan Internet Archive qeydi və icma müzakirəsi.",
        "url": "https://archive.org/details/win-8.1-english-x-64_20211019",
        "label": "Internet Archive",
        "secondary_url": "https://techcommunity.microsoft.com/discussions/windowsinsiderprogram/windows-8-1-iso-download-for-64-and-32-bit/4454650",
        "secondary_label": "Microsoft Q&A",
    },
    {
        "title": "Windows 8 ISO (Arxiv və Məlumat)",
        "desc": "Windows 8 / 8.1 buraxılışları ilə bağlı qorunan arxiv qeydi və Microsoft icma mənbəsi.",
        "url": "https://archive.org/details/win-8.1-english-x-64_202505",
        "label": "Internet Archive",
        "secondary_url": "https://learn.microsoft.com/en-us/answers/questions/3758419/download-windows-8-1-disc-image-iso-file",
        "secondary_label": "Microsoft Sual-Cavab",
    },
    {
        "title": "Windows 7 ISO (Microsoft Sənəd / Q&A)",
        "desc": "Microsoft rəsmi yükləmə mərkəzi sənədi (AIK ISO) və Windows 7 ISO quraşdırma bələdçisi qeydi.",
        "url": "https://www.microsoft.com/tr-tr/download/details.aspx?id=5753",
        "label": "Microsoft Yükləmə",
        "secondary_url": "https://learn.microsoft.com/en-us/answers/questions/3191777/windows-7-iso-download-link",
        "secondary_label": "Microsoft Q&A",
    },
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="az">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>VahidDev — Azərbaycanca Portal, ROM Oyunlar və Windows</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', Tahoma, sans-serif; }
        body {
            background: linear-gradient(135deg, #0b1120, #172554 55%, #0f172a);
            color: #f8fafc;
            min-height: 100vh;
            padding-bottom: 60px;
        }
        .container { max-width: 1160px; margin: 0 auto; padding: 0 20px; }
        header {
            padding: 22px 0;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 15px;
            border-bottom: 1px solid rgba(148, 163, 184, 0.2);
        }
        .logo { font-size: 24px; font-weight: 800; color: #38bdf8; letter-spacing: 0.5px; }
        nav { display: flex; flex-wrap: wrap; gap: 18px; }
        nav a {
            color: #cbd5e1;
            text-decoration: none;
            font-weight: 600;
            transition: color 0.2s;
        }
        nav a:hover { color: #38bdf8; }

        .hero {
            text-align: center;
            padding: 46px 10px 28px;
        }
        .hero h1 { font-size: 36px; margin-bottom: 12px; }
        .hero h1 span { color: #38bdf8; }
        .hero p { color: #94a3b8; max-width: 720px; margin: 0 auto; line-height: 1.6; }

        .notice {
            margin-top: 24px;
            background: rgba(15, 23, 42, 0.75);
            border: 1px solid rgba(56, 189, 248, 0.35);
            border-left: 4px solid #38bdf8;
            border-radius: 10px;
            padding: 14px 18px;
            color: #cbd5e1;
            font-size: 14px;
            line-height: 1.55;
        }

        .games-section, .windows-section { margin-top: 38px; }
        .section-head {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 14px;
            margin-bottom: 20px;
        }
        .section-head h2 { font-size: 26px; color: #f8fafc; }

        .controls {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            align-items: center;
        }
        .tab-btn {
            background: rgba(30, 41, 59, 0.85);
            color: #e2e8f0;
            border: 1px solid #334155;
            padding: 9px 16px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            transition: 0.2s;
        }
        .tab-btn.active, .tab-btn:hover {
            background: #38bdf8;
            color: #0f172a;
            border-color: #38bdf8;
        }
        .search-input {
            background: rgba(15, 23, 42, 0.9);
            border: 1px solid #334155;
            color: #f8fafc;
            padding: 9px 14px;
            border-radius: 8px;
            min-width: 220px;
            outline: none;
        }
        .search-input:focus { border-color: #38bdf8; }

        .console-block { margin-top: 28px; }
        .console-title {
            display: flex;
            align-items: center;
            justify-content: space-between;
            background: rgba(30, 41, 59, 0.75);
            border: 1px solid #334155;
            padding: 12px 18px;
            border-radius: 10px;
            margin-bottom: 14px;
        }
        .console-title h3 { font-size: 20px; color: #38bdf8; }
        .badge {
            background: rgba(56, 189, 248, 0.16);
            color: #7dd3fc;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 700;
        }

        .game-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 12px;
        }
        .game-card {
            background: rgba(15, 23, 42, 0.8);
            border: 1px solid #1e293b;
            border-radius: 10px;
            padding: 14px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 10px;
            transition: transform 0.2s, border-color 0.2s;
        }
        .game-card:hover {
            transform: translateY(-3px);
            border-color: #38bdf8;
        }
        .game-name { font-size: 14px; font-weight: 600; color: #f1f5f9; }
        .game-desc { font-size: 13px; color: #94a3b8; line-height: 1.45; }
        .game-links { display: flex; gap: 8px; flex-wrap: wrap; }
        .link-btn {
            font-size: 12px;
            text-decoration: none;
            padding: 6px 10px;
            border-radius: 6px;
            font-weight: 600;
            background: #38bdf8;
            color: #0f172a;
        }
        .link-btn.secondary {
            background: #1e293b;
            color: #cbd5e1;
            border: 1px solid #334155;
        }
        .hidden { display: none !important; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <div class="logo">VahidDev</div>
            <nav>
                <a href="#esas">Ana Səhifə</a>
                <a href="#oyunlar">Oyunlar</a>
                <a href="#psp-bolmesi">PSP (20)</a>
                <a href="#ps2-bolmesi">PS2 (20)</a>
                <a href="#ps1-bolmesi">PS1 (20)</a>
                <a href="#windows">Windows</a>
            </nav>
        </header>

        <section id="esas" class="hero">
            <h1>Salam, <span>Vahid</span> — Azərbaycanca Oyun Portalı</h1>
            <p>Oyun bölməsində PSP, PS2 və PS1 üzrə hər birində 20 populyar oyun siyahısı və Windows bölməsində ISO mənbə keçidləri yerləşdirilib.</p>
        </section>

        <div class="notice">
            <strong>Qeyd:</strong> Xarici ROM saytlarında (məsələn, Romsfun) birbaşa reklamsız fayl URL-i sabit olmur və reklam/yönləndirmə pəncərələri çıxa bilər. Aşağıdakı düymələr müvafiq oyun üçün axtarış/səhifə keçidi açır; yalnız emulyator formatlı arxiv/ISO faylları seçin və naməlum <code>.exe</code> fayllarını açmayın.
        </div>

        <section id="oyunlar" class="games-section">
            <div class="section-head">
                <h2>Oyun Bölməsi</h2>
                <div class="controls">
                    <button class="tab-btn active" onclick="filterConsole('all', this)">Hamısı (60)</button>
                    <button class="tab-btn" onclick="filterConsole('psp', this)">PSP (20)</button>
                    <button class="tab-btn" onclick="filterConsole('ps2', this)">PS2 (20)</button>
                    <button class="tab-btn" onclick="filterConsole('ps1', this)">PS1 (20)</button>
                    <input id="searchBox" class="search-input" type="text" placeholder="Oyun adına görə axtar..." oninput="applyFilters()">
                </div>
            </div>

            <div id="psp-bolmesi" class="console-block" data-console="psp">
                <div class="console-title">
                    <h3>PSP ROM Oyunları</h3>
                    <span class="badge">20 Oyun</span>
                </div>
                <div class="game-grid">
                    {% for g in psp_games %}
                    <div class="game-card" data-name="{{ g|lower }}">
                        <div class="game-name">{{ loop.index }}. {{ g }}</div>
                        <div class="game-links">
                            <a class="link-btn" target="_blank" rel="noopener noreferrer" href="https://romsfun.com/?s={{ g|urlencode }}">Romsfun Axtar</a>
                            <a class="link-btn secondary" target="_blank" rel="noopener noreferrer" href="https://www.google.com/search?q={{ (g + ' PSP ROM')|urlencode }}">Axtarış</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
            </div>

            <div id="ps2-bolmesi" class="console-block" data-console="ps2">
                <div class="console-title">
                    <h3>PS2 ROM Oyunları</h3>
                    <span class="badge">20 Oyun</span>
                </div>
                <div class="game-grid">
                    {% for g in ps2_games %}
                    <div class="game-card" data-name="{{ g|lower }}">
                        <div class="game-name">{{ loop.index }}. {{ g }}</div>
                        <div class="game-links">
                            <a class="link-btn" target="_blank" rel="noopener noreferrer" href="https://romsfun.com/?s={{ g|urlencode }}">Romsfun Axtar</a>
                            <a class="link-btn secondary" target="_blank" rel="noopener noreferrer" href="https://www.google.com/search?q={{ (g + ' PS2 ISO ROM')|urlencode }}">Axtarış</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
            </div>

            <div id="ps1-bolmesi" class="console-block" data-console="ps1">
                <div class="console-title">
                    <h3>PS1 ROM Oyunları</h3>
                    <span class="badge">20 Oyun</span>
                </div>
                <div class="game-grid">
                    {% for g in ps1_games %}
                    <div class="game-card" data-name="{{ g|lower }}">
                        <div class="game-name">{{ loop.index }}. {{ g }}</div>
                        <div class="game-links">
                            <a class="link-btn" target="_blank" rel="noopener noreferrer" href="https://romsfun.com/?s={{ g|urlencode }}">Romsfun Axtar</a>
                            <a class="link-btn secondary" target="_blank" rel="noopener noreferrer" href="https://www.google.com/search?q={{ (g + ' PS1 ROM')|urlencode }}">Axtarış</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
            </div>
        </section>

        <section id="windows" class="windows-section">
            <div class="console-title">
                <h3>Windows ISO Bölməsi (7 / 8 / 8.1 / 10)</h3>
                <span class="badge">4 Bölmə</span>
            </div>
            <div class="game-grid">
                {% for w in windows_isos %}
                <div class="game-card">
                    <div class="game-name">{{ w.title }}</div>
                    <div class="game-desc">{{ w.desc }}</div>
                    <div class="game-links">
                        <a class="link-btn" target="_blank" rel="noopener noreferrer" href="{{ w.url }}">{{ w.label }}</a>
                        <a class="link-btn secondary" target="_blank" rel="noopener noreferrer" href="{{ w.secondary_url }}">{{ w.secondary_label }}</a>
                    </div>
                </div>
                {% endfor %}
            </div>
        </section>
    </div>

    <script>
        let currentConsole = 'all';

        function filterConsole(consoleName, btn) {
            currentConsole = consoleName;
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            applyFilters();
        }

        function applyFilters() {
            const query = document.getElementById('searchBox').value.trim().toLowerCase();
            document.querySelectorAll('.console-block').forEach(block => {
                const cType = block.getAttribute('data-console');
                const consoleMatch = (currentConsole === 'all' || currentConsole === cType);
                block.classList.toggle('hidden', !consoleMatch);
                if (!consoleMatch) return;

                let visibleCount = 0;
                block.querySelectorAll('.game-card').forEach(card => {
                    const name = card.getAttribute('data-name');
                    const match = !query || name.includes(query);
                    card.classList.toggle('hidden', !match);
                    if (match) visibleCount++;
                });
                block.classList.toggle('hidden', visibleCount === 0);
            });
        }
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML_TEMPLATE,
        psp_games=PSP_GAMES,
        ps2_games=PS2_GAMES,
        ps1_games=PS1_GAMES,
        windows_isos=WINDOWS_ISOS,
    )

if __name__ == "__main__":
    app.run(debug=True)