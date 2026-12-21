#!/usr/bin/env python3
"""Build the ten-second continuation reference package from verified original files."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
SOURCES = [
    ('assets/MOM_FINAL_06_confronto_inicio_v1.png', 'REFERENCIA 1: cena, luz, geografia e defesa inicial; recompor por plano'),
    ('assets/CHAR_02_capa_aprovada.png', 'REFERENCIA 2: identidade e equipamento do guerreiro'),
    ('assets/MOM_duas_formas_aprovadas.png', 'REFERENCIA 3: apenas Mom revelada a direita, seis bracos'),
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
    prompt = PROD / 'MOM_FINAL_10S_PROMPT_V07_FAST_REFERENCES.txt'
    text = prompt.read_text()
    assert len(text) < 4500 and len(text.encode()) < 4800
    ranges = [(0, 1.7), (1.7, 3.5), (3.5, 4.5), (4.5, 5.1), (5.1, 7.6), (7.6, 9), (9, 10)]
    assert sum(b-a for a, b in ranges) == 10
    manifest = {
        'status': 'proposta_para_revisao_nao_executada',
        'source_video': 'renders/mom_01/original.mp4',
        'previous_video_context_frame': {'index_zero_based': 1042, 'timestamp_seconds': 1042/24, 'file': 'renders/mom_01/ultimo_frame.png'},
        'generated_scene_reference': {'file': SOURCES[0][0], 'status': 'proposta', 'original': '/workspace/generated_images/exec-f47fea1d-0f20-41fb-9fae-b78ec6458407.png', 'prompt': 'generation_sources/MOM_FINAL_V06_IMAGE_PROMPT.txt'},
        'images': images,
        'upload_roles': [{'file': i['file'], 'ui_option': 'As Reference'} for i in images],
        'reference_tokens': {f'@image{i}': f'image{i}.png' for i in range(1, 4)},
        'start_frame': 'Vazio; imagem de batalha e referencia de cena sem fixar camera.',
        'reference_token_check': 'Conferir rotulos da interface e ajustar o prompt se necessario.',
        'latest_received_attempt': 'renders/mom_final_tentativa_01/original.mp4',
        'input_choice': 'Usuario escolheu tres referencias e rejeitou plano unico; Fast com montagem de sete planos.',
        'end_frame': 'Deixar vazio: nao ha arte de estado final prescrita.',
        'prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(text.encode()), 'sha256': hashlib.sha256(prompt.read_bytes()).hexdigest()},
        'proposed_settings': {'duration_seconds': 10, 'resolution': '480p', 'tempo': 'Fast', 'frame_rate': 24, 'language': 'Japanese', 'aspect_ratio': '16:9', 'unlimited': 'Off (captura)', 'style_visible_label': '1980s Retro Sci... (truncado na captura)' },
        'budget': 'Captura anterior: 10 creditos; saldo atual apos tentativa e custo novo nao conferidos.',
        'continuity': 'Sete planos com cortes; continuidade de acao entre planos, sem exigencia de plano-sequencia ou emenda exata.',
        'blocks': [{'start': a, 'end': b} for a,b in ranges],
        'dialogue': [{'speaker': 'Mom', 'text': 'なにっ!?', 'time_seconds': [4.5, 5.1]}, {'speaker': 'protagonista', 'text': '幻術はもう効かない。見つけた。', 'time_seconds': [5.1, 7.6]}],
        'new_generated_art': 0,
    }
    mpath = PROD / 'MOM_FINAL_10S_MANIFEST.json'
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    output = ROOT / 'Mom_Final_10s.zip'
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'mom_final_10s/' + item['file'])
        for name in ['MOM_FINAL_10S_PROMPT_V07_FAST_REFERENCES.txt', 'MOM_FINAL_10S.md', 'MOM_FINAL_CONFIGURACAO.md', 'MOM_FINAL_10S_MANIFEST.json']:
            z.write(PROD / name, 'mom_final_10s/' + name)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for item in images:
            assert hashlib.sha256(z.read('mom_final_10s/' + item['file'])).hexdigest() == item['sha256']
        assert z.read('mom_final_10s/' + prompt.name) == prompt.read_bytes()
    print(f'Verified: three visual references, seven-shot edit, {len(images)} visual input, {len(text)}-character prompt, ten-second proposed continuation, ZIP {output.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
