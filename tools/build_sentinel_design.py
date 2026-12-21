#!/usr/bin/env python3
"""Package the proposed Sentinel reference and conditional 45-second draft."""
from pathlib import Path
import hashlib
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
OUT = PROD / 'sentinela'


def main():
    inv = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    known = {e['arquivo']: e for e in inv['imagens_locais_verificadas']}
    image = PROD / 'assets/SENTINELA_design_v1.png'
    entry = known['assets/SENTINELA_design_v1.png']
    assert hashlib.sha256(image.read_bytes()).hexdigest() == entry['sha256']
    frame = PROD / 'assets/CONT_SENTINELA_ultimo_frame_Mom_aceito.png'
    assert frame.read_bytes() == (PROD / 'renders/mom_final_aceito/ultimo_frame.png').read_bytes()
    prompt = OUT / 'PROMPT_45S_BASE_V01.txt'
    text = prompt.read_text()
    ranges = [(int(a), int(b)) for a,b in re.findall(r'^(\d+)-(\d+)s ', text, re.M)]
    assert sum(b-a for a,b in ranges) == 45 and ranges[0][0] == 0 and ranges[-1][1] == 45
    assert all(ranges[i][1] == ranges[i+1][0] for i in range(len(ranges)-1))
    assert len(text) < 4500 and len(text.encode()) < 4800
    assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2', '@image3'}
    assert all(t in text for t in ['終わりだ。', '千鳥！', 'loses consciousness', 'LOWER LEFT', 'BEHIND', 'rear-lateral'])
    manifest = {
        'status': 'design_v01_aprovado_pelo_usuario',
        'asset': entry,
        'generation_original': '/workspace/generated_images/exec-8bbb8277-78b7-4496-87ef-cab9a4b2339f.png',
        'generation_prompt': 'generation_sources/SENTINELA_DESIGN_V01_PROMPT.txt',
        'design_features_proposed': {'height_metres': 3.2, 'arms': 2, 'legs': 2, 'head': 1, 'armor': 'ferro negro, elmo fechado, cordas', 'vulnerability': 'juncao sob axila direita envolve costelas ate costas; intacta na ficha'},
        'image_views': 'frente/tres_quartos, costas, detalhe; um unico Sentinela',
        'current_user_priority': 'Design aprovado; envio atual em PROMPT_45S_V04_ANIME_STUDIO.txt e DIRECAO_V04_ANIME_STUDIO.md.',
        'new_scene': {'duration_seconds': 45, 'confirmed_by_user': True, 'pace': 'Fast', 'language': 'Japanese', 'style': ['Realistic Seinen', '1990s Retro Cel', 'atmosfera sombria de Berserk'], 'video_submitted_by_agent': False},
        'accepted_previous_video': 'renders/mom_final_aceito/original.mp4',
        'continuity_frame': known['assets/CONT_SENTINELA_ultimo_frame_Mom_aceito.png'],
        'draft_prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(text.encode()), 'sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(), 'status': 'historico_base_v01_substituido_pela_v02', 'shots': [{'start': a, 'end': b} for a,b in ranges]},
        'proposed_reference_roles': {'@image1': 'Hizukiman ficha', '@image2': 'Sentinela V01 aprovado', '@image3': 'Ultimo quadro real do filme aceito'},
        'all_reference_images_upload_as': 'Reference, conferir compatibilidade/rotulos antes de enviar',
        'ui_style_screenshots': 'Nomes/intencao registrados em DESIGN_V01.md; imagens embutidas sem originais locais identificados.',
    }
    (OUT / 'MANIFEST_V01.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    names = ['DESIGN_V01.md', 'CONTINUACAO_45S.md', 'PROMPT_45S_BASE_V01.txt', 'MANIFEST_V01.json']
    package = ROOT / 'Sentinela_Design_V01.zip'
    with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(image, 'sentinela_design_v01/SENTINELA_design_v1.png')
        for name in names:
            z.write(OUT / name, 'sentinela_design_v01/' + name)
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None
        assert z.read('sentinela_design_v01/SENTINELA_design_v1.png') == image.read_bytes()
        for name in names:
            assert z.read('sentinela_design_v01/' + name) == (OUT / name).read_bytes()
    print(f'Verified approved Sentinel asset, accepted frame, single 45-second draft ({len(text)} characters), Japanese calls, ending and ZIP.')


if __name__ == '__main__':
    main()
