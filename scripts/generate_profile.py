"""Gera os SVGs do perfil do GitHub: header, cards de projeto e estatísticas.

Roda localmente ou pelo GitHub Actions, que atualiza as estatísticas
públicas uma vez por dia usando a API pública do GitHub.
"""

import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "profile"
USER = "devHiagoAlves"

BG = "#0a0e14"
PANEL = "#11161f"
PANEL2 = "#161c28"
VIOLET = "#7c3aed"
AMBER = "#d29922"
GREEN = "#3fb950"
BORDER = "#263041"
TEXT = "#e6edf3"
MUTED = "#8b949e"
PURPLE = "#a371f7"
TEAL = "#2dd4bf"
RED = "#f85149"
BLUE = "#58a6ff"


DEFS = f"""
<defs>
  <linearGradient id="grad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{VIOLET}"/>
    <stop offset="0.55" stop-color="{PURPLE}"/>
    <stop offset="1" stop-color="{TEAL}"/>
  </linearGradient>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" fill="none" stroke="{BORDER}" stroke-width="0.6" opacity="0.45"/>
  </pattern>
</defs>
"""


def svg(width, height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Segoe UI, Helvetica, Arial, sans-serif">'
        f"{DEFS}"
        f'<rect width="{width}" height="{height}" rx="14" fill="{BG}"/>'
        f'<rect width="{width}" height="{height}" rx="14" fill="url(#grid)"/>'
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" '
        f'fill="none" stroke="url(#grad)" stroke-width="1.6"/>{body}</svg>'
    )


def header():
    dots = "".join(
        f'<circle cx="{30 + i * 26}" cy="30" r="7" fill="{c}"/>'
        for i, c in enumerate([RED, AMBER, GREEN])
    )
    log_lines = [
        ("07:10:01", "Failed password", "192.168.1.50", RED),
        ("07:10:09", "Failed password", "192.168.1.50", RED),
        ("07:10:15", "Failed password", "203.0.113.8", AMBER),
        ("07:10:22", "Accepted password", "10.0.0.15", GREEN),
    ]
    logs = ""
    for i, (time, event, ip, color) in enumerate(log_lines):
        y = 118 + i * 30
        logs += f"""
        <circle cx="646" cy="{y - 5}" r="4" fill="{color}"/>
        <text x="660" y="{y}" font-size="12" fill="{MUTED}" font-family="monospace">{time}</text>
        <text x="732" y="{y}" font-size="12" fill="{TEXT}" font-family="monospace">{event}</text>
        <text x="646" y="{y + 15}" font-size="11" fill="{color}" font-family="monospace">from {ip}</text>
        """
    body = f"""
    <rect width="900" height="58" rx="14" fill="{PANEL}" opacity="0.92"/>
    <rect y="42" width="900" height="16" fill="{PANEL}" opacity="0.92"/>
    {dots}
    <text x="122" y="37" font-size="15" fill="{MUTED}" font-family="monospace">hiago@purple-team:~/soc</text>
    <rect x="714" y="16" width="158" height="28" rx="14" fill="none" stroke="{TEAL}"/>
    <circle cx="734" cy="30" r="5" fill="{TEAL}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/>
    </circle>
    <text x="748" y="35" font-size="13" font-weight="700" fill="{TEAL}">MONITORANDO</text>
    <text x="48" y="132" font-size="54" font-weight="800" fill="{TEXT}">Hiago Alves</text>
    <rect x="50" y="150" width="210" height="5" rx="2.5" fill="url(#grad)"/>
    <text x="48" y="192" font-size="27" font-weight="700" fill="url(#grad)">Purple Team</text>
    <text x="238" y="192" font-size="25" fill="{TEXT}">| SOC, logs e redes</text>
    <text x="48" y="226" font-size="17" fill="{MUTED}">ADS + MBA em Segurança da Informação</text>
    <rect x="48" y="248" width="540" height="44" rx="10" fill="{PANEL2}" stroke="{BORDER}"/>
    <text x="66" y="276" font-size="16" fill="{TEAL}" font-family="monospace">$ analisar_alerta --verificar --classificar</text>
    <rect x="498" y="260" width="10" height="20" fill="{TEAL}">
      <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
    </rect>
    <rect x="622" y="76" width="248" height="216" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
    <text x="646" y="102" font-size="13" font-weight="700" fill="{PURPLE}" letter-spacing="2">AUTH.LOG AO VIVO</text>
    {logs}
    <rect x="0" y="58" width="900" height="3" fill="url(#grad)" opacity="0.5">
      <animate attributeName="y" values="58;317;58" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0.55;0" dur="7s" repeatCount="indefinite"/>
    </rect>
    """
    return svg(900, 320, body)


def scanner_visual():
    cells = ""
    open_ports = {22, 80, 443, 3389}
    ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 3306, 3389, 8080]
    for i, port in enumerate(ports):
        x = 28 + (i % 7) * 56
        y = 118 + (i // 7) * 34
        color = GREEN if port in open_ports else BORDER
        fill = PANEL2 if port in open_ports else PANEL
        cells += f"""
        <rect x="{x}" y="{y}" width="48" height="26" rx="6" fill="{fill}" stroke="{color}"/>
        <text x="{x + 24}" y="{y + 18}" font-size="12" text-anchor="middle"
              fill="{GREEN if port in open_ports else MUTED}" font-family="monospace">{port}</text>
        """
    return cells


def redaudit_visual():
    rows = [("192.168.1.50", 3, RED, 230), ("203.0.113.8", 1, AMBER, 77)]
    out = ""
    for i, (ip, count, color, w) in enumerate(rows):
        y = 128 + i * 38
        out += f"""
        <text x="28" y="{y}" font-size="13" fill="{MUTED}" font-family="monospace">{ip}</text>
        <rect x="150" y="{y - 13}" width="{w}" height="16" rx="8" fill="{color}" opacity="0.85"/>
        <text x="{162 + w}" y="{y}" font-size="14" font-weight="700" fill="{color}">{count}x</text>
        """
    out += f'<text x="28" y="198" font-size="12" fill="{MUTED}">tentativas de login que falharam, por IP</text>'
    return out


def aws_visual():
    items = [("MFA", TEAL), ("IAM", PURPLE), ("CloudTrail", BLUE), ("GuardDuty", RED), ("S3 privado", AMBER), ("KMS", GREEN)]
    out = ""
    for i, (label, color) in enumerate(items):
        x = 28 + (i % 3) * 136
        y = 116 + (i // 3) * 42
        out += f"""
        <rect x="{x}" y="{y}" width="124" height="32" rx="8" fill="{PANEL2}" stroke="{BORDER}"/>
        <circle cx="{x + 16}" cy="{y + 16}" r="5" fill="{color}"/>
        <text x="{x + 28}" y="{y + 21}" font-size="13" font-weight="600" fill="{TEXT}">{label}</text>
        """
    return out


def project_card(title, subtitle, status, color, icon, visual):
    chip_w = 34 + len(status) * 8
    body = f"""
    <rect x="24" y="22" width="58" height="58" rx="14" fill="{PANEL2}" stroke="{color}"/>
    <text x="53" y="58" font-size="17" font-weight="800" text-anchor="middle"
          fill="{color}" font-family="monospace">{icon}</text>
    <text x="98" y="50" font-size="26" font-weight="800" fill="{TEXT}">{title}</text>
    <text x="98" y="76" font-size="15" fill="{MUTED}">{subtitle}</text>
    <rect x="{416 - chip_w}" y="30" width="{chip_w}" height="28" rx="14" fill="{PANEL2}" stroke="{color}"/>
    <circle cx="{431 - chip_w}" cy="44" r="4" fill="{color}"/>
    <text x="{442 - chip_w}" y="49" font-size="13" font-weight="600" fill="{color}">{status}</text>
    {visual}
    """
    return svg(440, 212, body)


def fetch_stats():
    def get(url):
        req = urllib.request.Request(url, headers={"User-Agent": "profile-generator"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.load(resp)

    try:
        user = get(f"https://api.github.com/users/{USER}")
        repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100")
    except Exception:
        return None
    langs = [r.get("language") for r in repos if r.get("language")]
    return {
        "repos": user.get("public_repos", len(repos)),
        "followers": user.get("followers", 0),
        "python": langs.count("Python"),
        "html": langs.count("HTML"),
    }


def stats_card(stats):
    items = [
        ("Repositórios públicos", stats["repos"], PURPLE),
        ("Projetos em destaque", 3, BLUE),
        ("Projetos em Python", stats["python"], TEAL),
        ("Projetos em HTML", stats["html"], RED),
    ]
    cells = ""
    for i, (label, value, color) in enumerate(items):
        x = 36 + i * 215
        cells += f"""
        <text x="{x}" y="88" font-size="38" font-weight="700" fill="{color}">{value}</text>
        <text x="{x}" y="114" font-size="15" fill="{MUTED}">{label}</text>
        """
    body = f"""
    <text x="36" y="34" font-size="17" font-weight="600" fill="{TEXT}">Atividade pública no GitHub</text>
    {cells}
    """
    return svg(900, 124, body)


def main():
    PROFILE.mkdir(parents=True, exist_ok=True)
    files = {
        "header.svg": header(),
        "project-scanner.svg": project_card(
            "scanner-portas", "Varredura TCP de portas 1 a 1024", "Concluído", BLUE, "&lt;/&gt;", scanner_visual()
        ),
        "project-redaudit.svg": project_card(
            "RedAudit", "Analisador de logs de autenticação", "v1", RED, "LOG", redaudit_visual()
        ),
        "project-aws.svg": project_card(
            "AWS Baseline", "Segurança em conta AWS de estudos", "Próximo", TEAL, "AWS", aws_visual()
        ),
    }
    stats = fetch_stats()
    if stats is not None:
        files["stats.svg"] = stats_card(stats)
    for name, content in files.items():
        (PROFILE / name).write_text(content, encoding="utf-8")
        print("gerado", name)


if __name__ == "__main__":
    main()
