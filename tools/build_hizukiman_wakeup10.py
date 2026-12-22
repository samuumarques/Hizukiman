#!/usr/bin/env python3
"""Build the 10-second post-genjutsu scene with exact archived references."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
SCENE = PROD / 'paart' / 'despertar_10s'


def main():
    prompt = SCENE / 'PROMPT_10S_V01.txt'
    text = prompt.read_text()
    assert len(text) < 4500 and len(text.encode()) < 4800
    assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2', '@image3'}
    inventory = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    entries = {e['arquivo']: e for e in inventory['imagens_locais_verificadas']}
    images = []
    for i, name in enumerate(['HIZUKIMAN_ficha_anime90_v1.png',
                              'HIZUKIMAN_mascara_dano_anime90_v1.png',
                              'SANTUARIO_anime90_v1.png'], 1):
        source = PROD / 'assets' / name
        entry = entries['assets/' + name]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == entry['sha256']
        with Image.open(source) as im:
            im.verify()
        images.append({'slot': '@image' + str(i), 'file': f'image{i}.png',
                       'source': 'assets/' + name, 'sha256': entry['sha256'],
                       'dimensions': entry['dimensoes'], 'source_status': entry['status']})
    lines = re.findall('“([^”]+)”', text)
    assert len(lines) == 2
    manifest = {
        'scene': 'Hizukiman wakes from genjutsu; familiar voice cliffhanger',
        'version': 'V01', 'status': 'proposta_preparada_a_pedido_usuario',
        'duration_seconds': 10, 'style': ['1990s Retro Cel', 'Fight', 'Fear'],
        'tempo': 'Fast', 'fps': 24, 'language': 'Japanese',
        'resolution': '480p', 'aspect_ratio': '16:9', 'variations': 1,
        'upload_mode': 'As Reference', 'start_frame': None, 'end_frame': None,
        'prompt_file': prompt.name, 'characters': len(text), 'utf8_bytes': len(text.encode()),
        'prompt_sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(),
        'spoken_cues_japanese': lines,
        'timing_blocks': [[0, 2], [2, 6], [6, 7.5], [7.5, 10]],
        'images': images, 'credits_reported_by_user': 10,
        'balance_or_price_verified': False, 'new_images_generated_this_revision': 0,
        'video_submitted': False, 'existing_film_edited': False,
        'continuity': 'Head and both arms attached from first shot; prior injuries and mask damage persist. No regeneration. Helper identity unknown.',
    }
    path = SCENE / 'MANIFEST_V01.json'
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    files = {e['file']: PROD / e['source'] for e in images}
    for p in [prompt, SCENE / 'CONFIGURACAO_V01.md', path]:
        files[p.name] = p
    out = ROOT / 'Hizukiman_Despertar_10s.zip'
    prefix = 'hizukiman_despertar_10s/'
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, source in files.items():
            z.write(source, prefix + name)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(files)
        for name, source in files.items():
            assert z.read(prefix + name) == source.read_bytes()
    print(f'{out.name}: 3 exact images, 2 Japanese lines, 10s, {len(text)} characters. ZIP verified.')


if __name__ == '__main__':
    main()
