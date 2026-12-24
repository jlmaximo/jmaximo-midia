# Motor "vox" em código (24/12/2026, Jorge: "fazer os vídeos via código, focado em vox animation"). Episódio de teste: C01 na versão de retenção (gancho v2, ~30 s).
# As 4 versões usam as mesmas falas, mudando só o estilo: papel (paper cutout explainer), spot (dark spotlight text), podcast (podcast clip) e museu (museum poster).
FALAS = [
    ("Tem certificação de IA que saiu de linha, e tem gente estudando pra ela até hoje.", "x", dict(at=["certificação", "linha,", "hoje."])),
    ("Em trinta segundos eu te mostro as três que valem a pena agora.", "x", dict(at=["trinta", "três", "agora."])),
    ("Primeiro, os fundamentos: AI-901 da Microsoft ou AI Practitioner da AWS.", "x", dict(at=["fundamentos:", "AI-901", "Practitioner"])),
    ("Segundo, quem constrói: a AI-103, que substituiu a AI-102.", "x", dict(at=["Segundo,", "AI-103,", "AI-102."])),
    ("E a terceira é a que ninguém faz: levar pra produção, com o Professional ML Engineer do Google.", "x", dict(at=["terceira", "ninguém", "produção,", "Google."])),
    ("Agora o cuidado: as vagas que pediam a ML Specialty da AWS caíram 86%.", "x", dict(at=["cuidado:", "Specialty", "caíram"])),
    ("Comente CERTIFICAÇÃO e eu te mando o roteiro com os links.", "x", dict(at=["CERTIFICAÇÃO", "roteiro"])),
]
VIDEOS_VOX = {s: dict(titulo="C01 vox · " + s, estilo=s, scenes=FALAS) for s in ["vox-papel", "vox-spot", "vox-podcast", "vox-museu"]}
