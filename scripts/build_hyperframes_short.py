#!/usr/bin/env python3
"""Build a local HyperFrames project from a 2ex-lab Short Markdown brief.

Uses only Python's standard library. It does not publish, upload, call paid APIs,
fetch media, or generate narration. Narration can be supplied as a local file.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "docs" / "shorts" / "short-001-o-que-e-dupla-excepcionalidade.md"
COLORS = {
    "background": "#EFCD92",
    "ink": "#1D2321",
    "muted": "#555F59",
    "brand": "#1B5E41",
    "accent": "#075C3B",
}


def _section(markdown: str, start: str, end: str) -> str:
    pattern = re.compile(
        rf"^##\s+{re.escape(start)}[^\n]*\n(.*?)(?=^##\s+{re.escape(end)}|\Z)",
        re.M | re.S,
    )
    match = pattern.search(markdown)
    if not match:
        raise ValueError(f"Seção Markdown não encontrada: {start}")
    return match.group(1).strip()


def _plain(value: str) -> str:
    value = re.sub(r"\*\*(.*?)\*\*", r"\1", value)
    return " ".join(value.split()).strip()


def _normalize_for_match(value: str) -> str:
    return re.sub(r"[^\w]+", "", value.casefold(), flags=re.UNICODE)


def parse_short(markdown: str) -> tuple[list[str], list[str]]:
    script_section = _section(markdown, "2.", "3.")
    script_paragraphs = [_plain(p) for p in re.split(r"\n\s*\n", script_section) if _plain(p)]
    visual_section = _section(markdown, "3.", "4.")
    visual: list[str] = []
    captions: list[str] = []
    has_caption_column = False
    for line in visual_section.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        if cells[0].lower() in {"unidade", "---", ":---"} or re.fullmatch(r"[-: ]+", cells[0]):
            continue
        if re.fullmatch(r"[-: ]+", cells[1]):
            continue
        visual.append(_plain(cells[1]))
        if len(cells) >= 4 and cells[3]:
            has_caption_column = True
            captions.append(_plain(cells[3]))
        elif has_caption_column:
            raise ValueError("Todas as linhas do storyboard precisam preencher Fala correspondente.")

    if not script_paragraphs:
        raise ValueError("O roteiro falado está vazio.")
    if not visual:
        raise ValueError("A tabela de storyboard não contém telas.")
    if not has_caption_column:
        if len(script_paragraphs) != len(visual):
            raise ValueError(
                "Roteiro e storyboard têm quantidades diferentes. Acrescente a coluna "
                "Fala correspondente à tabela para mapear falas e telas sem inferência."
            )
        captions = script_paragraphs

    source_text = _normalize_for_match(" ".join(script_paragraphs))
    mapped_text = _normalize_for_match(" ".join(captions))
    if source_text != mapped_text:
        raise ValueError(
            "A coluna Fala correspondente precisa preservar integralmente o roteiro falado, "
            "na mesma ordem, sem omissões nem acréscimos."
        )
    if len(captions) != len(visual):
        raise ValueError("Cada tela precisa ter exatamente uma Fala correspondente.")
    return captions, visual

def _probe_duration(path: Path) -> float:
    if not shutil.which("ffprobe"):
        raise RuntimeError("ffprobe não encontrado. Instale FFmpeg ou gere o projeto sem narração.")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        check=True, capture_output=True, text=True,
    )
    try:
        duration = float(result.stdout.strip())
    except ValueError as exc:
        raise RuntimeError("Não foi possível ler a duração do áudio de narração.") from exc
    if duration <= 0:
        raise RuntimeError("A duração do áudio precisa ser positiva.")
    return duration


def _timings(spoken: list[str], target_duration: float | None) -> list[tuple[float, float]]:
    weights = [max(1, len(re.findall(r"\b\w+\b", line, flags=re.UNICODE))) for line in spoken]
    if target_duration is None:
        durations = [max(2.8, count / 2.35 + 0.85) for count in weights]
    else:
        usable = max(target_duration, len(spoken) * 1.5)
        total = sum(weights)
        durations = [usable * weight / total for weight in weights]
    result: list[tuple[float, float]] = []
    cursor = 0.0
    for duration in durations:
        result.append((cursor, duration))
        cursor += duration
    return result


def _srt_time(seconds: float) -> str:
    milliseconds = round(seconds * 1000)
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{milliseconds:03}"


def render_project(spoken: list[str], visual: list[str], output: Path, voiceover: Path | None = None) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    assets = output / "assets"
    assets.mkdir(exist_ok=True)
    compositions = output / "compositions"
    compositions.mkdir(exist_ok=True)
    if voiceover and not voiceover.is_file():
        raise FileNotFoundError(f"Arquivo de narração não encontrado: {voiceover}")
    voice_duration = _probe_duration(voiceover) if voiceover else None
    timings = _timings(spoken, voice_duration)
    total_duration = sum(duration for _, duration in timings)

    audio_markup = ""
    voiceover_name = None
    if voiceover:
        suffix = voiceover.suffix.lower() or ".wav"
        voiceover_name = f"voiceover{suffix}"
        shutil.copy2(voiceover, assets / voiceover_name)
        audio_markup = (
            f'<audio id="voiceover" class="clip" data-start="0" '
            f'data-duration="{voice_duration:.3f}" data-track-index="1" '
            f'src="assets/{voiceover_name}"></audio>'
        )

    hosts, captions = [], []
    for index, (spoken_line, display_line, timing) in enumerate(zip(spoken, visual, timings), start=1):
        start, duration = timing
        end = start + duration
        scene_id = f"scene-{index:02d}"
        hosts.append(
            f'<div id="{scene_id}" class="clip" data-composition-id="{scene_id}" '
            f'data-composition-src="compositions/{scene_id}.html" '
            f'data-start="{start:.3f}" data-duration="{duration:.3f}" '
            f'data-track-index="0" data-width="1080" data-height="1920"></div>'
        )
        scene_html = f'''<template>
<style>
  #root {{ position: absolute; inset: 0; background: var(--brand-light); }}
  .scene {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; padding: 0 20% 18%; background: var(--brand-light); color: var(--ink); }}
  .copy {{ width: 100%; text-align: left; }}
  .eyebrow {{ margin: 0 0 70px; color: var(--brand-accent); font-size: 28px; line-height: 1.6; font-weight: 700; letter-spacing: .08em; }}
  .eyebrow span {{ padding: 0 10px; }}
  h1 {{ margin: 0; max-width: 100%; font-size: 72px; line-height: 1.05; letter-spacing: -.02em; font-weight: 700; overflow-wrap: anywhere; }}
  .caption {{ margin: 70px 0 0; max-width: 100%; color: var(--ink); font-size: 28px; line-height: 1.75; font-weight: 400; }}
  .signature {{ position: absolute; left: 20%; right: 20%; bottom: 34%; margin: 0; color: var(--brand-accent); font-size: 28px; line-height: 1.6; font-weight: 700; letter-spacing: .07em; }}
</style>
<div id="root" data-composition-id="{scene_id}" data-width="1080" data-height="1920">
  <section class="scene" data-hold>
    <div id="{scene_id}-copy" class="copy">
      <p class="eyebrow">2ex-lab <span>·</span> DUPLA EXCEPCIONALIDADE</p>
      <h1>{html.escape(display_line)}</h1>
      <p class="caption">{html.escape(spoken_line)}</p>
    </div>
    <p class="signature">CIÊNCIA · TECNOLOGIA · EXPERIÊNCIA HUMANA</p>
  </section>
</div>
<script>
  const tl = gsap.timeline({{ paused: true }});
  tl.fromTo("#{scene_id}-copy", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "power2.out" }}, 0);
  tl.to("#{scene_id}-copy", {{ opacity: 0, y: -8, duration: 0.18, ease: "power1.in" }}, {max(duration - 0.18, 0):.3f});
  window.__timelines = window.__timelines || {{}};
  window.__timelines["{scene_id}"] = tl;
</script>
</template>
'''
        (compositions / f"{scene_id}.html").write_text(scene_html, encoding="utf-8")
        captions.append(f"{index}\n{_srt_time(start)} --> {_srt_time(end)}\n{spoken_line}\n")

    html_doc = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>2ex-lab · Short 001</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
  :root {{
    --brand-light: {COLORS['background']};
    --ink: {COLORS['ink']};
    --ink-muted: {COLORS['muted']};
    --brand-accent: {COLORS['brand']};
    --accent: {COLORS['accent']};
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; width: 100%; height: 100%; overflow: hidden; background: var(--brand-light); }}
  body {{ font-family: Inter, Arial, sans-serif; color: var(--ink); }}
  #short-001 {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--brand-light); }}
</style>
</head>
<body>
<div id="short-001" data-composition-id="short-001" data-start="0" data-duration="{total_duration:.3f}" data-fps="30" data-width="1080" data-height="1920">
{chr(10).join(hosts)}
{audio_markup}
<script>
  window.__timelines = window.__timelines || {{}};
  window.__timelines["short-001"] = gsap.timeline({{ paused: true }});
</script>
</div>
</body>
</html>
'''
    (output / "index.html").write_text(html_doc, encoding="utf-8")
    (output / "captions.srt").write_text("\n".join(captions), encoding="utf-8")
    metadata = {
        "project": "2ex-lab-short-001",
        "source": "docs/shorts/short-001-o-que-e-dupla-excepcionalidade.md",
        "composition": {"width": 1080, "height": 1920, "fps": 30, "duration_seconds": round(total_duration, 3)},
        "brand_tokens": COLORS,
        "scene_count": len(spoken),
        "voiceover": {"included": bool(voiceover), "file": voiceover_name, "duration_seconds": voice_duration},
        "caption_timing": "estimated-proportional; requires human synchronization review" if voiceover else "estimated-from-reading-rate; no narration audio supplied",
        "publication_status": "internal-review-only",
        "publish_authorized": False,
    }
    (output / "production.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme = f'''# 2ex-lab · HyperFrames Short 001

Projeto local gerado do roteiro Markdown do repositório. Não publica nem envia arquivos.

## Requisitos
- Node.js >=22.19.0 (o padrão do repositório é 22.23.4)
- FFmpeg (inclui ffprobe se fornecer narração)
- HyperFrames CLI 0.10.15, executada via npx sem instalar dependências no site Astro

## Execução local simplificada
Com Bash, Python 3, Node.js >=22.19.0, FFmpeg/FFprobe e internet:
bash scripts/render_hyperframes_short.sh

O MP4 fica em artifacts/hyperframes/short-001/renders/short-001-review.mp4; os diagnósticos ficam em reports/doctor.json e reports/check.json. O comando não envia, compartilha nem publica.

Para apenas gerar o projeto sem renderizar:
python scripts/build_hyperframes_short.py

## Comandos manuais
export HYPERFRAMES_NO_TELEMETRY=1
npx --yes hyperframes@0.10.15 browser ensure
npx --yes hyperframes@0.10.15 doctor --json
npx --yes hyperframes@0.10.15 lint
npx --yes hyperframes@0.10.15 check --json --safe-zone shorts --at-transitions
npx --yes hyperframes@0.10.15 snapshot --at 0,3,8

## Renderizar um vídeo de revisão
npx --yes hyperframes@0.10.15 render --quality draft --output renders/short-001-review.mp4

## Narração
Para incluir uma gravação local, gere novamente o projeto com --voiceover caminho/para/narracao.wav.
O gerador mede a duração com ffprobe e distribui as legendas proporcionalmente ao texto. Isso é apenas uma estimativa inicial: sincronização, pausas, pronúncia e cortes precisam de revisão humana.

Sem arquivo de voz, o projeto é uma prévia visual silenciosa. Não sintetiza voz nem chama APIs. A CLI pode enviar telemetria de uso; use HYPERFRAMES_NO_TELEMETRY=1 para desativá-la.

## Tipografia
Inter 400/700 é fornecida pelo runtime HyperFrames. GSAP 3.14.2 é carregado uma única vez pelo CDN fixado, requisito do lint oficial. Não há dependência externa para fontes.

## Estrutura
index.html monta a composição principal; compositions/ contém uma subcomposição HTML por tela. captions.srt e production.json acompanham o projeto.

## Validação automatizada
O workflow .github/workflows/hyperframes-validation.yml executa doctor, lint, check, snapshot e render em runner efêmero. O MP4 é validado e apagado ao final; nenhum artefato é enviado ou disponibilizado como preview público. A telemetria fica desativada por HYPERFRAMES_NO_TELEMETRY=1.

## Salvaguardas
- Fonte editorial: {DEFAULT_SOURCE.name}.
- Paleta Brand Kit v2: fundo {COLORS['background']}, texto {COLORS['ink']}, apoio {COLORS['muted']}.
- Sem B-roll, imagens externas, APIs, serviços pagos, upload, agendamento ou publicação.
- captions.srt e production.json acompanham o HTML para inspeção.
- Revisão humana e autorização explícita continuam obrigatórias.
'''
    (output / "README.md").write_text(readme, encoding="utf-8")
    return metadata

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=Path("artifacts/hyperframes/short-001"))
    parser.add_argument("--voiceover", type=Path, help="Arquivo local de narração; não é gerado pelo script.")
    args = parser.parse_args()
    spoken, visual = parse_short(args.source.read_text(encoding="utf-8"))
    metadata = render_project(spoken, visual, args.output, args.voiceover)
    print(json.dumps({"output": str(args.output), **metadata}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
