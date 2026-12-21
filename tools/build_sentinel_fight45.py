#!/usr/bin/env python3
"""Build the current Anime Studio Sentinel package, keeping prior versions archived."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
OUT = PROD / 'sentinela'
SOURCES = [
    ('assets/HIZUKIMAN_ficha_anime90_v1.png', 'Nova ficha de Hizukiman no anime90; identidade inicial intacta.'),
    ('assets/SENTINELA_ficha_anime90_v1.png', 'Nova ficha anime90 do mesmo Sentinela; armadura intacta.'),
    ('assets/POS_MOM_anime90_v2.png', 'Abertura no novo anime90, pose/cenario, mascara INTACTA antes do impacto.'),
    ('assets/HIZUKIMAN_mascara_dano_anime90_v1.png', 'Somente geometria do dano APOS primeiro soco; nao define estado de abertura ou cor dos olhos.'),
]
RANGES = [(0, 8), (8, 15), (15, 19), (19, 25), (25, 32), (32, 36), (36, 41), (41, 45)]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    known = {e['arquivo']: e for e in json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())['imagens_locais_verificadas']}
    images = []
    for slot, (source, role) in enumerate(SOURCES, 1):
        data = (PROD / source).read_bytes()
        assert sha(data) == known[source]['sha256']
        assert known[source]['status'] in {'proposta', 'aprovado'}
        images.append({'slot': slot, 'file': f'image{slot}.png', 'token': f'@image{slot}', 'source': source, 'role': role, 'sha256': sha(data), 'status': known[source]['status']})
    assert (PROD / 'assets/CONT_SENTINELA_ultimo_frame_Mom_aceito.png').read_bytes() == (PROD / 'renders/mom_final_aceito/ultimo_frame.png').read_bytes()
    assert known['assets/CHAR_02_capa_aprovada.png']['status'] == 'aprovado'
    assert known['assets/SENTINELA_design_v1.png']['status'] == 'aprovado'
    prompt = OUT / 'PROMPT_45S_V05_ANIME_STUDIO.txt'
    assert prompt.read_bytes() == (OUT / 'PROMPT_45S_V04_ANIME_STUDIO.txt').read_bytes()
    data = prompt.read_bytes()
    text = data.decode()
    assert len(text) < 4500 and len(data) < 4800
    assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2', '@image3', '@image4'}
    assert [(int(a), int(b)) for a,b in re.findall(r'^(\d+)-(\d+)s:', text, re.M)] == RANGES
    assert sum(b-a for a,b in RANGES) == 45
    assert all(RANGES[i][1] == RANGES[i+1][0] for i in range(len(RANGES)-1))
    assert all(t in text for t in ['殺してやる！', '終わりだ。', '千鳥！', 'ONLY AFTER first punch', 'EXACT missing shape', 'EVERY punch', 'NONE lands', 'blood again', 'coughs', 'loses consciousness', 'BEHIND', 'rear-lateral'])
    manifest = {
        'version': 'sentinela_v05_referencias_anime90',
        'status': 'preparado_para_revisao_sem_execucao',
        'canonical_designs': [{'character': 'Hizukiman', 'source': 'assets/CHAR_02_capa_aprovada.png', 'status': 'aprovado'}, {'character': 'Sentinela', 'source': 'assets/SENTINELA_design_v1.png', 'status': 'aprovado'}],
        'current_revision': 'Adaptar fichas dos dois personagens ao estilo elogiado pelo usuario; novas fichas propostas, designs de origem preservados.',
        'story_prompt_identical_to': 'PROMPT_45S_V04_ANIME_STUDIO.txt',
        'budget': {'generations_requested_now': 1, 'duration_seconds': 45, 'credits_visible_in_user_screenshot': 45, 'account_or_balance_checked': False, 'agent_video_submissions': 0},
        'settings_observed_or_requested': {'ui': 'Anime Studio', 'style_genre_color_label': '1990s Retro Cel, Fight, Fear', 'tempo_frame_rate_label': 'Fast, 24fps', 'frame_rate': 24, 'language': 'Japanese', 'aspect_ratio': '16:9', 'resolution': '480p', 'duration_seconds': 45, 'mode': 'Reference', 'start_frame': None, 'end_frame': None},
        'images': images,
        'upload_roles': [{'file': i['file'], 'ui_option': 'As Reference'} for i in images],
        'reference_label_check_required': True,
        'prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(data), 'sha256': sha(data)},
        'time_blocks': [{'start': a, 'end': b} for a,b in RANGES],
        'generated_reference_art': [
            {'slot': 1, 'status': known[SOURCES[0][0]]['status'], 'original_generation': '/workspace/generated_images/exec-2852d4b2-8003-411f-bee7-4c87ec98177f.png', 'generation_prompt': 'generation_sources/HIZUKIMAN_FICHA_ANIME90_V01_PROMPT.txt', 'based_on': ['assets/CHAR_02_capa_aprovada.png', 'assets/POS_MOM_anime90_v2.png'], 'purpose': 'mesmo Hizukiman, acabamento anime90 uniforme'},
            {'slot': 2, 'status': known[SOURCES[1][0]]['status'], 'original_generation': '/workspace/generated_images/exec-ea2a87da-1fde-4aec-85b3-f85acd0957d4.png', 'generation_prompt': 'generation_sources/SENTINELA_FICHA_ANIME90_V01_PROMPT.txt', 'based_on': ['assets/SENTINELA_design_v1.png', 'assets/HIZUKIMAN_ficha_anime90_v1.png'], 'purpose': 'mesmo Sentinela, acabamento anime90 uniforme'},
            {'slot': 3, 'status': known[SOURCES[2][0]]['status'], 'original_generation': '/workspace/generated_images/exec-f00ec4ff-545f-4fe9-90df-8a5400a41ccb.png', 'generation_prompt': 'generation_sources/POS_MOM_ANIME90_V02_PROMPT.txt', 'based_on': ['assets/POS_MOM_referencia_estilizada_v1.png', 'assets/FX_02_raio_aprovado.png'], 'exact_video_frame': False},
            {'slot': 4, 'status': known[SOURCES[3][0]]['status'], 'original_generation': '/workspace/generated_images/exec-94f4993e-cb52-4365-8e94-1fc30d9c56ff.png', 'generation_prompt': 'generation_sources/HIZUKIMAN_MASCARA_DANO_ANIME90_V01_PROMPT.txt', 'based_on': ['assets/POS_MOM_anime90_v2.png', 'assets/CHAR_02_capa_aprovada.png'], 'purpose': 'dano persistente, valido depois do primeiro soco; proposta de quarta referencia'}
        ],
        'successful_mom_prompt_reference': 'referencias/PROMPT_MOM_RETORNO_ANIME_STUDIO.md',
        'user_reported_previous_result': 'Usuario disse que o primeiro resultado foi bom; nao foi anexado novo MP4 de Sentinela nesta mensagem. Revisao baseada no feedback e no exemplo/prompt de Mom fornecidos.',
        'entry_interpretation': 'Ataque vindo por tras/ponto cego de Hizukiman; nao Sentinela socando com as costas voltadas ao alvo.',
        'blood': {'style': 'respingos curtos de tinta vermelha de anime, sem ferida interna', 'distinct_early_events_proposed': ['soco inicial', 'primeira joelhada', 'nova joelhada/tosse']},
        'mask_damage': {'starts': 'primeiro soco', 'side': 'inferior esquerdo anatomico, direita para quem observa frontalmente', 'shape_source': SOURCES[3][0], 'persists_through_last_frame': True, 'ultra_instinct_does_not_heal': True, 'original_right_broken_horn_is_separate': True},
        'ultra_instinct': {'awakening_seconds': [15, 19], 'punch_dodges_seconds': [19, 25], 'every_fast_punch_misses': True, 'no_healing': True},
        'armor_causality': 'Flecha no fecho sob axila DIREITA; katana abre placa ate costas; Chidori entra pela abertura posterior/lateral.',
        'dialogue': [
            {'speaker': 'Sentinela', 'text': '殺してやる！', 'romanization': 'Koroshite yaru!', 'meaning_pt': 'Eu vou te matar!', 'time_block': [0, 8], 'delivery': 'grito grave junto do soco inicial'},
            {'speaker': 'Hizukiman', 'text': '終わりだ。', 'romanization': 'Owari da.', 'meaning_pt': 'Acabou.', 'time_block': [32, 36], 'delivery': 'baixo e firme, atras do Sentinela'},
            {'speaker': 'Hizukiman', 'text': '千鳥！', 'romanization': 'Chidori!', 'time_block': [36, 41], 'delivery': 'gritado na saida da investida'}
        ],
        'ending': 'Sentinela derrotado; Hizukiman inconsciente ao lado, respirando fraco, mesmo dano de mascara, armas coerentes.',
        'new_generated_images_this_revision': 2,
        'generated_reference_images_current_packet': 4,
        'prior_images_and_prompts_preserved': True,
    }
    (OUT / 'MANIFEST_PROMPT_V05.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    names = [prompt.name, 'DIRECAO_V04_ANIME_STUDIO.md', 'REFERENCIAS_V05_ANIME90.md', 'CONFIGURACAO_V05_ANIME_STUDIO.md', 'MANIFEST_PROMPT_V05.json']
    package = ROOT / 'Sentinela_AnimeStudio_45s.zip'
    with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'sentinela_animestudio_45s/' + item['file'])
        for name in names:
            z.write(OUT / name, 'sentinela_animestudio_45s/' + name)
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None
        for item in images:
            assert sha(z.read('sentinela_animestudio_45s/' + item['file'])) == item['sha256']
        for name in names:
            assert z.read('sentinela_animestudio_45s/' + name) == (OUT / name).read_bytes()
    print(f'Verified Anime Studio V05 (story text unchanged): 4 exact reference files, 45 seconds, three Japanese lines, blood beats, persistent mask, all-dodged punches, ZIP; {len(text)} chars / {len(data)} bytes.')


if __name__ == '__main__':
    main()
