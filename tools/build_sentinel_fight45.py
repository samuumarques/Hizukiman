#!/usr/bin/env python3
"""Build the approved Sentinel fight V03 with exact reference images."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
OUT = PROD / 'sentinela'
SOURCES = [
    ('assets/CHAR_02_capa_aprovada.png', 'Hizukiman: identidade e equipamento.'),
    ('assets/SENTINELA_design_v1.png', 'Um unico Sentinela aprovado nas tres vistas.'),
    ('assets/POS_MOM_referencia_estilizada_v1.png', 'Nova arte pos-Mom: estetica, roupa, arma, chuva e luz; proposta de cena inicial.'),
]
RANGES = [(0, 3), (3, 7), (7, 10), (10, 14), (14, 18), (18, 23), (23, 27), (27, 31), (31, 34), (34, 36), (36, 40), (40, 45)]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    known = {e['arquivo']: e for e in json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())['imagens_locais_verificadas']}
    images = []
    for slot, (source, role) in enumerate(SOURCES, 1):
        data = (PROD / source).read_bytes()
        assert sha(data) == known[source]['sha256']
        assert known[source]['status'] == 'aprovado' if slot < 3 else known[source]['status'] in {'proposta', 'aprovado'}
        images.append({'slot': slot, 'file': f'image{slot}.png', 'token': f'@image{slot}', 'source': source, 'role': role, 'sha256': sha(data), 'status': known[source]['status']})
    assert (PROD / 'assets/CONT_SENTINELA_ultimo_frame_Mom_aceito.png').read_bytes() == (PROD / 'renders/mom_final_aceito/ultimo_frame.png').read_bytes()
    prompt = OUT / 'PROMPT_45S_V03.txt'
    data = prompt.read_bytes()
    text = data.decode()
    assert len(text) < 4500 and len(data) < 4800
    assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2', '@image3'}
    assert [(int(a), int(b)) for a,b in re.findall(r'^(\d+)-(\d+)s ', text, re.M)] == RANGES
    assert sum(b-a for a,b in RANGES) == 45
    assert all(RANGES[i][1] == RANGES[i+1][0] for i in range(len(RANGES)-1))
    assert all(t in text for t in ['Bane-style', 'HEADBUTT', 'KNEE', 'SIX rapid punches', 'EVERY punch', 'None lands', '終わりだ。', '千鳥！', 'loses consciousness', 'LOWER LEFT', 'BEHIND', 'rear opening'])
    manifest = {
        'version': 'sentinela_prompt_v03',
        'status': 'prompt_preparado_para_revisao_sem_execucao',
        'sentinel_design': {'source': SOURCES[1][0], 'status': 'aprovado', 'user_approval': 'aprovado.'},
        'budget': {'generations_requested_now': 1, 'duration_seconds': 45, 'account_checked': False, 'agent_video_submissions': 0},
        'settings': {'model': 'Kling/Higgsfield, conferir tela atual', 'mode': 'Reference', 'duration_seconds': 45, 'aspect_ratio': '16:9', 'pace': 'Fast se houver seletor; FAST no prompt', 'generation_mode': 'Director se oferecido no Kling direto', 'language': 'Japanese', 'start_frame': None, 'end_frame': None, 'resolution': 'Conferir resolucao/custo na tentativa disponivel; nao assumir gratuidade.'},
        'images': images,
        'upload_roles': [{'file': i['file'], 'ui_option': 'As Reference'} for i in images],
        'reference_label_check_required': True,
        'new_reference_3': {'type': 'nova_arte_estilizada', 'status': known[SOURCES[2][0]]['status'], 'original_generation': '/workspace/generated_images/exec-baa4fa02-b1e4-434e-a5d0-293d0f93961b.png', 'generation_prompt': 'generation_sources/POS_MOM_REFERENCIA_ESTILIZADA_V01_PROMPT.txt', 'based_on': ['assets/CONT_SENTINELA_ultimo_frame_Mom_aceito.png', 'assets/CHAR_02_capa_aprovada.png'], 'exact_video_frame': False},
        'original_video_frame_preserved': 'assets/CONT_SENTINELA_ultimo_frame_Mom_aceito.png',
        'prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(data), 'sha256': sha(data)},
        'shots': [{'start': a, 'end': b} for a,b in RANGES],
        'explicit_user_additions': ['Sentinela aprovado.', 'Criar uma arte pos-Mom na estetica pedida em vez de usar o quadro extraido como entrada.', 'Surpresa sem aviso.', 'Varios socos, cabecada, joelhada e arremessos; movimento inspirado em Bane.', 'Apos Ultra Instinto, desviar de todos os socos velozes antes de disputar o combate.'],
        'brawler_pressure': {'range_seconds': [0, 14], 'moves': ['socos no corpo', 'gancho', 'clinche', 'cabecada', 'joelhada', 'dois arremessos']},
        'ultra_instinct_turn': {'awakening_seconds': [14, 18], 'punch_volley_seconds': [18, 23], 'all_punches_in_volley_miss': True, 'six_punches_is_agent_staging_proposal': True, 'no_healing': True},
        'damage_rule': 'Painel inferior ESQUERDO da mascara quebra na cabecada; manter. Chifre DIREITO ja era quebrado antes. Lado preciso do dano e aparencia prateada do Ultra Instinto sao propostas.',
        'armor_causality': 'Flecha no fecho sob axila DIREITA; katana solta placa que envolve costelas ate costas; Chidori entra pela abertura posterior/lateral.',
        'weapon_states': 'Katana inicialmente em direita; embainha para arco; pousa arco para sacar; embainha antes de Chidori; final com katana embainhada e arco na pedra.',
        'dialogue': [{'speaker': 'Hizukiman', 'text': '終わりだ。', 'romanization': 'Owari da.', 'meaning_pt': 'Acabou.', 'time_seconds': [34, 36], 'delivery': 'baixo e firme, atras do Sentinela'}, {'speaker': 'Hizukiman', 'text': '千鳥！', 'romanization': 'Chidori!', 'time_seconds': [36, 40], 'delivery': 'gritado na saida da investida'}],
        'ending': 'Sentinela derrotado no chao; Hizukiman ferido, mascara danificada, Ultra Instinto cessa e ele perde a consciencia ao lado. Ambos imoveis.',
        'new_generated_images': 1,
    }
    (OUT / 'MANIFEST_PROMPT_V03.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    names = [prompt.name, 'DIRECAO_PROMPT_V03.md', 'CONFIGURACAO_45S_V03.md', 'MANIFEST_PROMPT_V03.json']
    package = ROOT / 'Sentinela_Kling_45s.zip'
    with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'sentinela_kling_45s/' + item['file'])
        for name in names:
            z.write(OUT / name, 'sentinela_kling_45s/' + name)
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None
        for item in images:
            assert sha(z.read('sentinela_kling_45s/' + item['file'])) == item['sha256']
        for name in names:
            assert z.read('sentinela_kling_45s/' + name) == (OUT / name).read_bytes()
    print(f'Verified approved design, 3 exact references, 45-second timing, brawler moves, all-dodged volley, dialogue, ending and ZIP; {len(text)} chars / {len(data)} bytes.')


if __name__ == '__main__':
    main()
