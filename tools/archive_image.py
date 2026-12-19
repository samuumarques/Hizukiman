#!/usr/bin/env python3
"""Archive exact image bytes and verify the on-disk project inventory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'production' / 'assets'
MANIFEST = ROOT / 'production' / 'ACERVO_VERIFICADO.json'


def inspect_image(path):
    with Image.open(path) as im:
        dimensions = list(im.size)
        im.verify()
    return {
        'arquivo': path.relative_to(ROOT / 'production').as_posix(),
        'dimensoes': dimensions,
        'bytes': path.stat().st_size,
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', nargs='?')
    parser.add_argument('name', nargs='?')
    parser.add_argument('--status', choices=['aprovado', 'proposta', 'historico'], default='proposta')
    parser.add_argument('--refresh', action='store_true')
    args = parser.parse_args()
    data = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    statuses = {e['arquivo']: e.get('status', 'nao_classificado')
                for e in data.get('imagens_locais_verificadas', [])}
    if args.source:
        if not args.name:
            parser.error('Forneça um nome de destino.')
        rel = Path(args.name)
        if rel.is_absolute() or '..' in rel.parts:
            parser.error('O destino precisa permanecer em production/assets.')
        source = Path(args.source).resolve(strict=True)
        target = (ASSETS / rel).resolve()
        if not target.is_relative_to(ASSETS.resolve()):
            parser.error('Destino fora de production/assets.')
        with Image.open(source) as im:
            im.verify()
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if target.read_bytes() != source.read_bytes():
                parser.error('Destino existente difere da origem; use outro nome.')
        else:
            shutil.copy2(source, target)
        if source.read_bytes() != target.read_bytes():
            raise RuntimeError('Arquivo copiado difere da origem.')
        statuses[target.relative_to(ROOT / 'production').as_posix()] = args.status
    elif not args.refresh:
        parser.error('Forneça origem e nome ou use --refresh.')
    entries = []
    for path in sorted(ASSETS.rglob('*')):
        if path.is_file() and path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp'}:
            entry = inspect_image(path)
            entry['status'] = statuses.get(entry['arquivo'], 'nao_classificado')
            entries.append(entry)
    data['imagens_locais_verificadas'] = entries
    data['originais_transferidos_verificados'] = [
        inspect_image(path)
        for path in sorted((ROOT / 'production' / 'originais_transferidos').rglob('*.png'))
    ]
    data['estado_do_acervo'] = 'parcial' if data.get('artes_exibidas_na_conversa_sem_arquivo_local') else 'completo_conforme_inventario'
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(dir=MANIFEST.parent, prefix='.inventario-', suffix='.json')
    try:
        with os.fdopen(fd, 'w') as stream:
            stream.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        os.replace(temp, MANIFEST)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)
    print(f'{len(entries)} imagens locais verificadas; inventário atualizado.')


if __name__ == '__main__':
    main()
