#!/usr/bin/env python3
"""Build and verify the ten-image V04 review package without editing image bytes."""
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PRODUCTION = ROOT / 'production'
OUTPUT = PRODUCTION / 'higgsfield_v04'
SOURCES = [
    ('assets/CHAR_02_capa_aprovada.png', 'Protagonista com capa; roupa e silhueta'),
    ('originais_transferidos/Imagens/image2.png', 'Menina; ficha do pacote original'),
    ('assets/GUARDIOES_01_quatro_aprovados.png', 'Quatro pares humano/demônio'),
    ('assets/GUARDIOES_02_tres_adicionais_aprovados.png', 'Três pares humano/demônio'),
    ('assets/MOM_duas_formas_aprovadas.png', 'Mom: velada à esquerda e revelada à direita'),
    ('assets/CHAR_01_detalhes_base.png', 'Detalhes de máscara e tatuagem; conservar capa do slot 1'),
    ('assets/ENV_01_clareira_proposta.png', 'Clareira, poça e torii na base da escadaria'),
    ('assets/ENV_02_altar_proposta.png', 'Patamar e altar no alto'),
    ('assets/COMBATE_09_cerco_fogo_v1.png', 'Cerco e bola de fogo para afastar'),
    ('assets/COMBATE_10_cerco_raio_v1.png', 'Preparação do Raikiri que matará alguns guardiões'),
]


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    entries = []
    for slot, (relative, role) in enumerate(SOURCES, 1):
        source = PRODUCTION / relative
        destination = OUTPUT / f'image{slot}.png'
        with Image.open(source) as image:
            dimensions = list(image.size)
            image.verify()
        payload = source.read_bytes()
        if destination.exists() and destination.read_bytes() != payload:
            raise RuntimeError(f'Destination differs; preserve it before rebuilding: {destination}')
        if not destination.exists():
            shutil.copy2(source, destination)
        assert destination.read_bytes() == payload
        entries.append({
            'slot': slot, 'file': destination.name, 'source': relative,
            'role': role, 'dimensions': dimensions, 'bytes': len(payload),
            'sha256': hashlib.sha256(payload).hexdigest(),
        })
    assert len(list(OUTPUT.glob('*.png'))) == len(entries) == 10
    timeline = json.loads((PRODUCTION / 'DECUPAGEM_V04.json').read_text())
    shots = timeline['shots']
    assert shots[0]['in'] == 0 and shots[-1]['out'] == timeline['duration_seconds'] == 45
    for shot in shots:
        assert shot['out'] > shot['in']
        assert (shot['in'] * 24).is_integer() if isinstance(shot['in'], float) else True
        assert (shot['out'] * 24).is_integer() if isinstance(shot['out'], float) else True
    for left, right in zip(shots, shots[1:]):
        assert left['out'] == right['in']
    assert sum(shot['out'] - shot['in'] for shot in shots) == 45
    prompt = (PRODUCTION / 'KLING_45S_PROMPT_V04.txt').read_text()
    import re
    assert set(re.findall(r'@image(\d+)\b', prompt)) == {str(i) for i in range(1, 11)}
    manifest = {
        'status': 'proposta_de_pacote_e_prompt_para_revisao',
        'image_count': 10, 'duration_seconds': 45,
        'images': entries,
        'validation': '10 exact image copies; PNG integrity; 18 shots cover 45 seconds without gaps; reference names match. No video generated or model behavior validated.',
    }
    (OUTPUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    for name in ['KLING_45S_PROMPT_V04.txt', 'DECUPAGEM_V04.json', 'REVISAO_V04.md']:
        shutil.copy2(PRODUCTION / name, OUTPUT / name)
    lines = [
        '# Referências V04 — ordem de upload', '',
        'Pacote proposto para revisão; nenhum vídeo gerado. Ler REVISAO_V04.md antes da execução.', '',
        '| Slot | Arquivo | Função |', '| --- | --- | --- |',
    ]
    for entry in entries:
        lines.append(f"| @image{entry['slot']} | {entry['file']} | {entry['role']} |")
    lines += ['', 'Arquivos copiados sem edição; origens e hashes em manifest.json.']
    (OUTPUT / 'README.md').write_text('\n'.join(lines) + '\n')
    archive = ROOT / 'Arquivo_Santuario.zip'
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for path in sorted(OUTPUT.iterdir()):
            if path.is_file():
                z.write(path, f'higgsfield_v04/{path.name}')
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for entry in entries:
            assert hashlib.sha256(z.read('higgsfield_v04/' + entry['file'])).hexdigest() == entry['sha256']
    print(f'Verified: 10 images, {len(shots)} proposed shots, 45 seconds, ZIP {archive.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
