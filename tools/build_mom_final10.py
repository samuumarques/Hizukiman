#!/usr/bin/env python3
"""Build the ten-second continuation reference package from verified original files."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
SOURCES = [
    ('assets/MOM_FINAL_06_confronto_inicio_v1.png', 'START FRAME proposto: confronto fisico ja em curso, ambos vivos'),
]


def main():
    saved = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    known = {i['arquivo']: i for i in saved['imagens_locais_verificadas']}
    images = []
    for slot, (source, role) in enumerate(SOURCES, 1):
        payload = (PROD / source).read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        assert digest == known[source]['sha256']
        images.append({'slot': slot, 'file': f'image{slot}.png', 'source': source, 'role': role, 'sha256': digest})
    prompt = PROD / 'MOM_FINAL_10S_PROMPT_V06_COMBATE.txt'
    text = prompt.read_text()
    assert len(text) < 4500 and len(text.encode()) < 4800
    ranges = [(0, 2.2), (2.2, 4.5), (4.5, 5.2), (5.2, 7.8), (7.8, 9), (9, 10)]
    assert sum(b-a for a, b in ranges) == 10
    manifest = {
        'status': 'proposta_para_revisao_nao_executada',
        'source_video': 'renders/mom_01/original.mp4',
        'previous_video_context_frame': {'index_zero_based': 1042, 'timestamp_seconds': 1042/24, 'file': 'renders/mom_01/ultimo_frame.png'},
        'generated_start_frame': {'file': SOURCES[0][0], 'status': 'proposta', 'original': '/workspace/generated_images/exec-f47fea1d-0f20-41fb-9fae-b78ec6458407.png', 'prompt': 'generation_sources/MOM_FINAL_V06_IMAGE_PROMPT.txt'},
        'images': images,
        'upload_roles': [{'file': 'image1.png', 'ui_option': 'As Start Frame'}],
        'additional_references': 'Nao usar: incompativeis com Start Frame na interface mostrada.',
        'input_choice': 'Nova imagem solicitada apos usuario relatar que a tentativa anterior nao deu certo.',
        'end_frame': 'Deixar vazio: nao ha arte de estado final prescrita.',
        'prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(text.encode()), 'sha256': hashlib.sha256(prompt.read_bytes()).hexdigest()},
        'proposed_settings': {'duration_seconds': 10, 'resolution': '480p', 'tempo': 'One take', 'frame_rate': 24, 'language': 'Japanese', 'aspect_ratio': '16:9', 'unlimited': 'Off (captura)', 'style_visible_label': '1980s Retro Sci... (truncado na captura)' },
        'budget': '10 creditos informados pelo usuario; custo atual precisa ser conferido antes de enviar',
        'continuity': 'Novo enquadramento mais proximo com confronto iniciado; plano-sequencia nos dez segundos novos. Nao e o ultimo quadro exato do filme anterior.',
        'blocks': [{'start': a, 'end': b} for a,b in ranges],
        'dialogue': [{'speaker': 'Mom', 'text': 'なにっ!?', 'time_seconds': [4.7, 5.1]}, {'speaker': 'protagonista', 'text': '幻術はもう効かない。見つけた。', 'time_seconds': [5.2, 7.8]}],
        'new_generated_art': 1,
    }
    mpath = PROD / 'MOM_FINAL_10S_MANIFEST.json'
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    output = ROOT / 'Mom_Final_10s.zip'
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'mom_final_10s/' + item['file'])
        for name in ['MOM_FINAL_10S_PROMPT_V06_COMBATE.txt', 'MOM_FINAL_10S.md', 'MOM_FINAL_CONFIGURACAO.md', 'MOM_FINAL_10S_MANIFEST.json']:
            z.write(PROD / name, 'mom_final_10s/' + name)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for item in images:
            assert hashlib.sha256(z.read('mom_final_10s/' + item['file'])).hexdigest() == item['sha256']
        assert z.read('mom_final_10s/' + prompt.name) == prompt.read_bytes()
    print(f'Verified: proposed generated start frame, {len(images)} visual input, {len(text)}-character prompt, ten-second proposed continuation, ZIP {output.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
