#!/usr/bin/env python3
"""Package Paart's 45-second scene, preserving archived reference bytes."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
SCENE = PROD / 'paart'
PROMPT = SCENE / 'PROMPT_45S_V02_ANIME_STUDIO.txt'
SOURCES = [
    'HIZUKIMAN_ficha_anime90_v1.png',
    'PAART_ficha_anime90_v1.png',
    'HIZUKIMAN_mascara_dano_anime90_v1.png',
    'SANTUARIO_anime90_v1.png',
]
LINES = [
    '千鳥！',
    'このまま殺しても、つまらん。',
    '第七・驚門、開！',
    '殺す価値もない。生き延びたら来い。面白いものを用意して待っている。',
]


def main():
    text = PROMPT.read_text()
    previous = (SCENE / 'PROMPT_45S_V01_ANIME_STUDIO.txt').read_text()
    assert text == previous.replace(
        '@image4 shrine/palette/rain ONLY, not standing pose or intact mask.',
        '@image4 EMPTY real shrine: landing, pavilion, rain and cel finish.')
    assert len(text) < 4500 and len(text.encode()) < 4800
    assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2', '@image3', '@image4'}
    blocks = [tuple(map(int, x)) for x in re.findall(r'(?m)^(\d+)-(\d+)s:', text)]
    assert blocks == [(0, 4), (4, 13), (13, 18), (18, 21), (21, 25), (25, 32), (32, 35), (35, 37), (37, 45)]
    assert sum(b - a for a, b in blocks) == 45
    assert re.findall('“([^”]+)”', text) == LINES
    assert text.rstrip().endswith('Reality injuries persist; nightmare mutilations stay illusory.')
    inventory = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    entries = {e['arquivo']: e for e in inventory['imagens_locais_verificadas']}
    images = []
    for i, name in enumerate(SOURCES, 1):
        p = PROD / 'assets' / name
        entry = entries['assets/' + name]
        assert hashlib.sha256(p.read_bytes()).hexdigest() == entry['sha256']
        with Image.open(p) as im:
            assert list(im.size) == entry['dimensoes']
            im.verify()
        images.append({'slot': '@image' + str(i), 'file': 'image' + str(i) + '.png',
                       'source': 'assets/' + name, 'sha256': entry['sha256'],
                       'dimensions': entry['dimensoes'], 'source_status': entry['status']})
    assert images[1]['source_status'] == 'aprovado'
    manifest = {
        'scene': 'Paart, aftermath of Sentinel / nightmare reveal', 'version': 'V02',
        'status': 'prompt_proposto_design_paart_aprovado',
        'duration_seconds': 45, 'tempo': 'Fast', 'fps': 24, 'language': 'Japanese',
        'resolution': '480p', 'aspect_ratio': '16:9',
        'style': ['1990s Retro Cel', 'Fight', 'Fear'],
        'upload_mode': 'As Reference', 'start_frame': None, 'end_frame': None,
        'prompt_file': PROMPT.name, 'characters': len(text), 'utf8_bytes': len(text.encode()),
        'prompt_sha256': hashlib.sha256(PROMPT.read_bytes()).hexdigest(),
        'timing_blocks': blocks, 'spoken_cues_japanese': LINES, 'images': images,
        'new_images_generated_this_revision': 1, 'video_submitted': False,
        'change_from_v01': 'Only image4 and its reference description changed; story, timing and Japanese dialogue are identical.',
        'image4_generation': json.loads((PROD / 'generation_sources' / 'SANTUARIO_ANIME90_V01_MANIFEST.json').read_text()),
        'continuity_note': 'No new Sentinel render received. Nightmare mutilations are not physical injuries. Prior mask damage persists.',
    }
    manifest_path = SCENE / 'MANIFEST_PROMPT_V02.json'
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    files = {e['file']: PROD / e['source'] for e in images}
    for p in [PROMPT, SCENE / 'CONFIGURACAO_45S_V02.md', SCENE / 'FALAS_V01.md',
              SCENE / 'SANTUARIO_ANIME90_V01.md', manifest_path]:
        files[p.name] = p
    out = ROOT / 'Paart_AnimeStudio_45s.zip'
    prefix = 'paart_animestudio_45s/'
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, path in files.items():
            z.write(path, prefix + name)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert len(z.namelist()) == len(files)
        for name, path in files.items():
            assert z.read(prefix + name) == path.read_bytes()
    print(f'{out.name}: 4 exact PNGs; {len(text)} characters; {len(blocks)} blocks / 45s; 4 Japanese cues. ZIP verified.')


if __name__ == '__main__':
    main()
