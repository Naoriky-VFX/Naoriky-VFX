# Gera README.md (português) e README.en.md (inglês) do perfil a partir dos mesmos dados.
# Uso (na raiz do repositório): python assets/fontes/gerar_readme.py
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parents[2]


def selo(texto, cor, link=None, logo=None):
    url = "https://img.shields.io/badge/" + quote(texto.replace("-", "--").replace("_", "__").replace(" ", "_")) + "-" + cor.lstrip("#")
    url += "?style=flat-square" + (f"&logo={logo}&logoColor=white" if logo else "")
    img = f'<img alt="{texto}" src="{url}" />'
    return f'<a href="{link}">{img}</a>' if link else img


DEMO = "https://naoriky-vfx.github.io/BSPA/demo/neonflix/"

# chave, link do título, link da imagem, nome, {pt: (texto, [selos]), en: (...)}, cor
DESTAQUES = [
    ("bspa", "https://github.com/Naoriky-VFX/BSPA", "Metodologia BSPA", "BSPA Methodology", "#29D7FF",
     ("Doze metodologias para construir software com agentes de IA, do agente sozinho até três IAs de empresas diferentes "
      "(Claude, Codex, Antigravity e OpenCode), cada uma com a sua equipe. Testada com as IAs reais.",
      [("12 metodologias", None), ("PT · EN", None), ("▶ demonstração ao vivo", DEMO)]),
     ("Twelve methodologies to build software with AI agents, from a single agent up to three AIs from different companies "
      "(Claude, Codex, Antigravity and OpenCode), each with its own team. Tested with the real AIs.",
      [("12 methodologies", None), ("EN · PT", None), ("▶ live demo", DEMO)])),
    ("selene", "https://github.com/Naoriky-VFX/NAORIKY-SELENE", "SELENE", "SELENE", "#A98BFF",
     ("Agente de programação com IA no terminal e no VS Code. Lê o projeto, escreve o código e roda os testes.",
      [("VS Code Marketplace", "https://marketplace.visualstudio.com/items?itemName=naoriky.selene"), ("TypeScript", None)]),
     ("AI coding agent in the terminal and in VS Code. It reads the project, writes the code and runs the tests.",
      [("VS Code Marketplace", "https://marketplace.visualstudio.com/items?itemName=naoriky.selene"), ("TypeScript", None)])),
    ("portfolio", "https://portfolio.programer.site", "Portfólio", "Portfolio", "#4FA3FF",
     ("Meu site, com carreira, capacidades e os projetos em produção.", [("site no ar", "https://portfolio.programer.site"), ("HTML · CSS · JS", None)]),
     ("My website, with career, skills and the projects in production.", [("live site", "https://portfolio.programer.site"), ("HTML · CSS · JS", None)])),
    ("horadrins", "https://naoriky-vfx.github.io/horadrins-builds/", "Diablo 4 Horadrins", "Diablo 4 Horadrins", "#E5484D",
     ("Builds de Diablo 4 e Path of Exile 2: centenas de builds de vários sites, separadas por site e por tier, com busca e os vídeos dos criadores.",
      [("site no ar", "https://naoriky-vfx.github.io/horadrins-builds/"), ("atualização automática", None)]),
     ("Diablo 4 and Path of Exile 2 builds: hundreds of builds from several sites, split by site and tier, with search and the creators' videos.",
      [("live site", "https://naoriky-vfx.github.io/horadrins-builds/"), ("auto-updated", None)])),
]

PRIVADOS = [
    ("geralt", "Geralt", "Geralt", "#F2A65A",
     ("Bot de IA para grupos de WhatsApp. Conversa como um amigo do grupo, lembra de cada pessoa, pesquisa com data, entende áudio, foto e vídeo e tem painel completo de controle.",
      ["WhatsApp", "em produção"]),
     ("AI bot for WhatsApp groups. It talks like a friend in the group, remembers each person, searches with dates, understands audio, photos and video, and has a full control panel.",
      ["WhatsApp", "in production"])),
    ("ubs", "Atendente UBS", "Health Center Assistant", "#3FB68B",
     ("Atendimento de unidade de saúde pelo WhatsApp, integrado ao e-SUS. Confere o cadastro, mostra os horários livres de verdade e registra o pedido no painel da atendente.",
      ["WhatsApp", "e-SUS"]),
     ("Public health center service over WhatsApp, integrated with e-SUS. It checks the patient record, shows the real free slots and logs the request in the staff panel.",
      ["WhatsApp", "e-SUS"])),
    ("financiamento", "Assistente de Financiamento", "Mortgage Assistant", "#5FD3B0",
     ("Pré-análise de crédito imobiliário pelo WhatsApp para correspondente bancário: simulação nos bancos, documentos e acompanhamento até o contrato.",
      ["WhatsApp", "Python · PostgreSQL · n8n"]),
     ("Mortgage pre-analysis over WhatsApp for a banking agent: bank simulations, documents and follow-up until the contract.",
      ["WhatsApp", "Python · PostgreSQL · n8n"])),
    ("tifa", "Tifa", "Tifa", "#F07BB4",
     ("Bot de IA amiga do grupo, gentil e educada, com o mesmo cérebro do Geralt e personalidade própria.", ["WhatsApp"]),
     ("A kind and polite AI friend for the group, with Geralt's brain and a personality of her own.", ["WhatsApp"])),
    ("d4builds", "Horadrins D4 Builds", "Horadrins D4 Builds", "#E8A33D",
     ("Site completo de Diablo 4: builds meta, lista de tiers, banco de dados do jogo, planejador de equipamento, tabelas de saque e mapa.",
      ["Astro · Tailwind"]),
     ("A full Diablo 4 site: meta builds, tier list, game database, gear planner, loot tables and map.", ["Astro · Tailwind"])),
]

TEC = [
    (("IA e automação", "AI and automation"), [("Claude Code", "D97757", "anthropic"), ("n8n", "EA4B71", "n8n")]),
    (("Back-end", "Back end"), [("Python", "3776AB", "python"), ("Node.js", "339933", "nodedotjs"), ("Java", "ED8B00", "openjdk"), ("PHP", "777BB4", "php")]),
    (("Front-end", "Front end"), [("TypeScript", "3178C6", "typescript"), ("Next.js", "000000", "nextdotjs"), ("Astro", "BC52EE", "astro"),
                                  ("Tailwind CSS", "06B6D4", "tailwindcss"), ("HTML5", "E34F26", "html5"), ("CSS", "663399", "css")]),
    (("Bancos de dados", "Databases"), [("PostgreSQL", "4169E1", "postgresql"), ("MySQL", "4479A1", "mysql")]),
    (("Infraestrutura", "Infrastructure"), [("Docker", "2496ED", "docker")]),
]

T = {
    "pt": dict(arq="README.md", alt_banner="Evandro Tavares: Engenheiro de IA e Full Stack Sênior. Agentes de IA, bots e sistemas completos, do código ao painel",
               idiomas='<b>Português</b> · <a href="README.en.md">English</a>', svg="assets/digitando.svg",
               alt_svg="Agentes de IA que trabalham em equipe, bots de WhatsApp rodando 24 horas, SaaS, painéis e automações, criador da Metodologia BSPA",
               ola="## Olá, eu sou o Evandro (Naoriky)",
               intro=("Engenheiro de IA e desenvolvedor full stack, com mais de 14 anos programando. Construo e coloco em produção "
                      "**agentes de IA, bots de WhatsApp, painéis, SaaS e automações**, do zero até o sistema rodando 24 horas.\n\n"
                      "Também criei a **Metodologia BSPA**, que faz vários agentes de IA (Claude, Codex, Antigravity e OpenCode) trabalharem juntos num mesmo projeto."),
               destaques="## Projetos em destaque", privados="## Bots e sistemas (código privado)",
               privados_txt="Projetos feitos para pessoas reais. O código é privado; as conversas nas imagens são ilustrativas.",
               tec="## Tecnologias", contato="## Contato", suf=""),
    "en": dict(arq="README.en.md", alt_banner="Evandro Tavares: Senior AI Engineer and Full Stack developer. AI agents, bots and complete systems, from code to dashboard",
               idiomas='<a href="README.md">Português</a> · <b>English</b>', svg="assets/digitando.en.svg",
               alt_svg="AI agents that work as a team, WhatsApp bots running 24/7, SaaS, dashboards and automations, creator of the BSPA Methodology",
               ola="## Hi, I'm Evandro (Naoriky)",
               intro=("AI engineer and full stack developer, programming for more than 14 years. I build and ship "
                      "**AI agents, WhatsApp bots, dashboards, SaaS and automations**, from scratch to a system running 24/7.\n\n"
                      "I also created the **BSPA Methodology**, which gets several AI agents (Claude, Codex, Antigravity and OpenCode) working together on the same project."),
               destaques="## Featured projects", privados="## Bots and systems (private code)",
               privados_txt="Projects built for real people. The code is private; the conversations in the images are illustrative.",
               tec="## Tech stack", contato="## Contact", suf=".en"),
}


def montar(lang):
    t, i = T[lang], (0 if lang == "pt" else 1)
    out = ['<p align="center">', f'  <img src="assets/banner.png" alt="{t["alt_banner"]}" width="100%" />', "</p>", "",
           f'<p align="center">{t["idiomas"]}</p>', "",
           f'<p align="center"><img src="{t["svg"]}" alt="{t["alt_svg"]}" /></p>', "", t["ola"], "", t["intro"], "", t["destaques"], "", "<table>"]
    for n, (chave, link, nome_pt, nome_en, cor, pt, en) in enumerate(DESTAQUES):
        texto, selos = (pt, en)[i]
        nome = (nome_pt, nome_en)[i]
        if n % 2 == 0:
            out.append("  <tr>")
        out += ['    <td width="50%" valign="top">',
                f'      <a href="{link}"><img src="assets/cards/{chave}{t["suf"]}.jpg" alt="{nome}" /></a>',
                f'      <h3><a href="{link}">{nome}</a></h3>',
                "      " + " ".join(selo(s, cor, l) for s, l in selos) + "<br/>",
                f"      {texto}", "    </td>"]
        if n % 2 == 1:
            out.append("  </tr>")
    out += ["</table>", "", t["privados"], "", t["privados_txt"], "", "<table>"]
    pares = [PRIVADOS[j:j + 2] for j in range(0, len(PRIVADOS), 2)]
    for par in pares:
        celulas = []
        for chave, nome_pt, nome_en, cor, pt, en in par:
            texto, selos = (pt, en)[i]
            nome = (nome_pt, nome_en)[i]
            celulas.append([f'      <img src="assets/cards/{chave}{t["suf"]}.jpg" alt="{nome}" />', f"      <h3>{nome}</h3>",
                            "      " + " ".join(selo(s, cor) for s in selos) + "<br/>", f"      {texto}"])
        if len(celulas) == 2:
            out.append("  <tr>")
            for c in celulas:
                out += ['    <td width="50%" valign="top">'] + c + ["    </td>"]
            out.append("  </tr>")
        else:  # último sozinho: centralizado, do mesmo tamanho dos outros
            out += ["  <tr>", '    <td colspan="2" align="center">', '      <table><tr><td width="460" valign="top">']
            out += [celulas[0][0].replace('" />', '" width="460" />')] + celulas[0][1:]
            out += ["      </td></tr></table>", "    </td>", "  </tr>"]
    out += ["</table>", "", t["tec"], "", "<table>"]
    for rotulo, itens in TEC:
        out.append(f"  <tr><td><b>{rotulo[i]}</b></td><td>" + " ".join(selo(nome, cor, logo=logo) for nome, cor, logo in itens) + "</td></tr>")
    out += ["</table>", "", t["contato"], "", "<p>",
            "  " + selo("Portfólio" if lang == "pt" else "Portfolio", "29D7FF", "https://portfolio.programer.site", "googlechrome"),
            "  " + selo("LinkedIn", "0A66C2", "https://www.linkedin.com/in/evandro-tavares-154679330/", "linkedin"),
            "  " + selo("dev.to", "0A0A0A", "https://dev.to/naoriky", "devdotto"),
            "</p>", ""]
    return "\n".join(out)


for lang in T:
    (RAIZ / T[lang]["arq"]).write_text(montar(lang), encoding="utf-8")
print("ok README.md e README.en.md")
