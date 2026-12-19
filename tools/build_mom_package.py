#!/usr/bin/env python3
"""Package existing approved artwork for the proposed Mom fight without editing it."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
SOURCES = [
    ('CHAR_02_capa_aprovada.png', 'Protagonista, capa e armas'),
    ('MOM_duas_formas_aprovadas.png', 'Mom, com uso da forma revelada nesta luta'),
    ('ENV_02_altar_proposta.png', 'Patamar e altar'),
    ('FX_01_bola_de_fogo_aprovada.png', 'Katon'),
    ('FX_02_raio_aprovado.png', 'Preparação do Raikiri'),
    ('CHAR_01_detalhes_base.png', 'Detalhes da máscara e tatuagem; manter capa do slot 1'),
]


def main():
    inventory = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    known = {i['arquivo']: i for i in inventory['imagens_locais_verificadas']}
    entries = []
    for slot, (name, role) in enumerate(SOURCES, 1):
        rel = 'assets/' + name
        payload = (PROD / rel).read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        assert digest == known[rel]['sha256'] and known[rel]['status'] == 'aprovado'
        entries.append({'slot': slot, 'file': f'image{slot}.png', 'source': rel, 'role': role, 'sha256': digest, 'bytes': len(payload)})
    manifest = {
        'status': 'selecao_e_prompt_propostos_nao_executados',
        'scene': 'Luta contra Mom; depois da morte dos sete guardiões',
        'settings_proposal': {'tempo': 'Fast', 'duration_seconds': 45, 'resolution': '480p', 'language': 'Japanese'},
        'supported_reference_count': 'Nao confirmado neste modo; o pacote oferece seis, com prioridades nos slots 1, 2 e 3.',
        'images': entries,
        'new_images_generated': 0,
        'image_edits': 0,
        'bow_dragon_reference': 'Ainda nao ha arte especifica aprovada; efeito descrito apenas no prompt.',
        'credit_authorization': 'Nao autorizada nesta etapa; custo atual nao cotado.',
    }
    compact = PROD / 'MOM_45S_PROMPT_COMPACTO_V02.txt'
    text = compact.read_text()
    assert len(text) < 4500 and len(text.encode()) < 4800
    manifest['preferred_prompt'] = {
        'file': compact.name, 'characters': len(text), 'utf8_bytes': len(text.encode()),
        'sha256': hashlib.sha256(compact.read_bytes()).hexdigest(),
        'reason': 'Original foi cortado por volta de 5000 caracteres; versao compacta preserva a finalizacao e as falas.',
    }
    mpath = PROD / 'MOM_REFERENCIAS_MANIFEST.json'
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    output = ROOT / 'Luta_Mom_Referencias.zip'
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as z:
        for entry in entries:
            z.write(PROD / entry['source'], 'luta_mom/' + entry['file'])
        for name in ['LUTA_MOM.md', 'MOM_45S_PROMPT_COMPACTO_V02.txt', 'MOM_PROMPT_TAMANHO.json', 'MOM_REFERENCIAS_MANIFEST.json']:
            z.write(PROD / name, 'luta_mom/' + name)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for entry in entries:
            assert hashlib.sha256(z.read('luta_mom/' + entry['file'])).hexdigest() == entry['sha256']
    print(f'Six approved, unchanged images packaged; ZIP {output.stat().st_size} bytes. No generation executed.')


if __name__ == '__main__':
    main()
