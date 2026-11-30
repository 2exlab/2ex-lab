from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro


SAMPLE_TEXT = """
A neuroplasticidade é a capacidade do sistema nervoso de modificar sua estrutura
e seu funcionamento em resposta às experiências, à aprendizagem e ao ambiente.
Esse processo envolve alterações nas conexões entre neurônios e pode ocorrer
ao longo de toda a vida. Na prática, fatores como sono adequado, atividade física
e aprendizagem contínua contribuem para a saúde cerebral. Os resultados, porém,
dependem do contexto, da idade e das características individuais.
"""

def main() -> None:
    model_path = Path("kokoro-v1.0.onnx")
    voices_path = Path("voices-v1.0.bin")
    output_path = Path("audio-sample/kokoro-pf-dora.wav")

    if not model_path.is_file() or not voices_path.is_file():
        raise FileNotFoundError("Os arquivos do modelo Kokoro não foram encontrados.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tts = Kokoro(str(model_path), str(voices_path))
    try:
        audio, sample_rate = tts.create(
            SAMPLE_TEXT,
            voice="pf_dora",
            speed=1.0,
            lang="pt-br",
        )
        sf.write(output_path, audio, sample_rate, subtype="PCM_16")
    finally:
        tts.voices.close()

    if not output_path.is_file() or output_path.stat().st_size < 10_000:
        raise RuntimeError("A amostra de áudio não foi gerada corretamente.")

    print(f"Amostra criada: {output_path} ({output_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
