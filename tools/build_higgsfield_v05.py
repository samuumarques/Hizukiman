#!/usr/bin/env python3
"""Package prompt V05 with the exact same ten image bytes and slots as V04."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'


def main():
    old = json.loads((PROD / 'higgsfield_v04/manifest.json').read_text())
    images = []
    for entry in old['images']:
        source = PROD / 'higgsfield_v04' / entry['file']
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        assert digest == entry['sha256']
        images.append({
            'slot': entry['slot'], 'file': entry['file'],
            'source': 'higgsfield_v04/' + entry['file'],
            'sha256': digest, 'role': entry['role'],
        })
    assert len(images) == 10 and {i['slot'] for i in images} == set(range(1, 11))
    prompt = (PROD / 'KLING_45S_PROMPT_V05.txt').read_text()
    import re
    assert set(re.findall(r'@image(\d+)\b', prompt)) == {str(i) for i in range(1, 11)}
    for required in ['Katon: Goukakyuu no Jutsu!', 'RAIKIRI!', 'All SEVEN are now dead', '1990s', '2D']:
        assert required in prompt
    blocks = [(0, 9), (9, 16), (16, 21), (21, 29), (29, 38), (38, 40.5), (40.5, 44.5), (44.5, 45)]
    assert sum(end - start for start, end in blocks) == 45
    alive = [7, 5, 5, 3, 0, 0, 0, 0]
    manifest = {
        'status': 'prompt_revisado_para_avaliacao_nao_executado',
        'image_policy': 'Mesmas dez imagens e mesma ordem da V04; nenhuma edição ou geração de imagem.',
        'style': 'anime 2D anos 90 com traço e acabamento modernos',
        'images': images,
        'prompt': {'file': 'KLING_45S_PROMPT_V05.txt', 'sha256': hashlib.sha256(prompt.encode()).hexdigest(), 'characters': len(prompt)},
        'proposed_blocks': [{'start': a, 'end': b, 'guardians_alive_at_end': n} for (a, b), n in zip(blocks, alive)],
        'casualty_split_status': 'Proposta: quatro por espada e três por Raikiri; os sete mortos antes da subida é requisito confirmado.',
    }
    path = PROD / 'PACOTE_V05_MANIFEST.json'
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    archive = ROOT / 'Arquivo_Santuario_V05.zip'
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for image in images:
            z.write(PROD / image['source'], 'higgsfield_v05/' + image['file'])
        for name in ['KLING_45S_PROMPT_V05.txt', 'REVISAO_V05_PROMPT.md', 'PACOTE_V05_MANIFEST.json']:
            z.write(PROD / name, 'higgsfield_v05/' + name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for image in images:
            assert hashlib.sha256(z.read('higgsfield_v05/' + image['file'])).hexdigest() == image['sha256']
        assert z.read('higgsfield_v05/KLING_45S_PROMPT_V05.txt') == prompt.encode()
    print(f'V05 verified: 10 unchanged references, 45-second proposed sequence, prompt {len(prompt)} characters; ZIP {archive.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
