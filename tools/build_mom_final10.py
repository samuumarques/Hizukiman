#!/usr/bin/env python3
"""Build the ten-second continuation reference package from verified original files."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
SOURCES = [
    ('assets/CONT_MOM_ultimo_frame_aceito.png', 'REFERENCIA 1: composicao desejada do inicio, ultimo quadro aceito'),
    ('assets/CHAR_02_capa_aprovada.png', 'REFERENCIA 2: identidade e equipamento do protagonista com capa'),
    ('assets/MOM_duas_formas_aprovadas.png', 'REFERENCIA 3: Mom revelada, lado direito da prancha, seis bracos'),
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
    original_frame = PROD / 'renders/mom_01/ultimo_frame.png'
    assert original_frame.read_bytes() == (PROD / SOURCES[0][0]).read_bytes()
    prompt = PROD / 'MOM_FINAL_10S_PROMPT_V05_REFERENCES.txt'
    text = prompt.read_text()
    assert len(text) < 4500 and len(text.encode()) < 4800
    ranges = [(0, 2.5), (2.5, 5.5), (5.5, 6.8), (6.8, 10)]
    assert sum(b-a for a, b in ranges) == 10
    manifest = {
        'status': 'proposta_para_revisao_nao_executada',
        'source_video': 'renders/mom_01/original.mp4',
        'source_frame': {'index_zero_based': 1042, 'timestamp_seconds': 1042/24, 'file': 'renders/mom_01/ultimo_frame.png'},
        'images': images,
        'reference_tokens': {f'@image{i}': f'image{i}.png' for i in range(1, 4)},
        'reference_token_check': 'Conferir na interface que os rotulos correspondem a esta ordem antes de gerar.',
        'upload_roles': [{'file': i['file'], 'ui_option': 'As Reference'} for i in images],
        'start_frame': 'Deixar vazio; usuario escolheu todas as imagens em As Reference.',
        'input_choice': 'Tres referencias; escolha expressa do usuario apos explicacao da diferenca para Start Frame.',
        'end_frame': 'Deixar vazio: nao ha arte de estado final prescrita.',
        'prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(text.encode()), 'sha256': hashlib.sha256(prompt.read_bytes()).hexdigest()},
        'proposed_settings': {'duration_seconds': 10, 'resolution': '480p', 'tempo': 'One take; fast physical action described in prompt'},
        'budget': '10 creditos informados pelo usuario; custo atual precisa ser conferido antes de enviar',
        'continuity': 'O prompt pede abertura conforme @image1 e plano-sequencia; referencias nao fixam tecnicamente o primeiro quadro nem garantem emenda exata.',
        'blocks': [{'start': a, 'end': b} for a,b in ranges],
        'dialogue': [{'speaker': 'Mom', 'text': 'なにっ!?', 'time_seconds': [2.1, 2.5]}, {'speaker': 'protagonista', 'text': '幻術はもう効かない。見つけた。', 'time_seconds': [2.7, 5.2]}],
        'new_generated_art': 0,
    }
    mpath = PROD / 'MOM_FINAL_10S_MANIFEST.json'
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    output = ROOT / 'Mom_Final_10s.zip'
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'mom_final_10s/' + item['file'])
        for name in ['MOM_FINAL_10S_PROMPT_V05_REFERENCES.txt', 'MOM_FINAL_10S.md', 'MOM_FINAL_CONFIGURACAO.md', 'MOM_FINAL_10S_MANIFEST.json']:
            z.write(PROD / name, 'mom_final_10s/' + name)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for item in images:
            assert hashlib.sha256(z.read('mom_final_10s/' + item['file'])).hexdigest() == item['sha256']
        assert z.read('mom_final_10s/' + prompt.name) == prompt.read_bytes()
    print(f'Verified: exact final frame, {len(images)} visual input, {len(text)}-character prompt, ten-second proposed continuation, ZIP {output.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
