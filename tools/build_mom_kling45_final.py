#!/usr/bin/env python3
"""Build one complete 45-second Mom finale from exact approved references."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
OUT = PROD / 'mom_kling_45s_final'
SOURCES = [
    ('assets/CHAR_02_capa_aprovada.png', 'Guerreiro com capa; identidade e equipamento.'),
    ('assets/MOM_duas_formas_aprovadas.png', 'Apenas Mom revelada, figura a direita, seis bracos.'),
]
RANGES = [(0, 3), (3, 7), (7, 11), (11, 15), (15, 19), (19, 22), (22, 25), (25, 29), (29, 33), (33, 36), (36, 40), (40, 43), (43, 45)]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    inventory = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    known = {i['arquivo']: i for i in inventory['imagens_locais_verificadas']}
    images = []
    for slot, (source, role) in enumerate(SOURCES, 1):
        data = (PROD / source).read_bytes()
        assert sha(data) == known[source]['sha256'] and known[source]['status'] == 'aprovado'
        images.append({'slot': slot, 'file': f'image{slot}.png', 'token': f'@image{slot}', 'source': source, 'role': role, 'sha256': sha(data)})
    prompt = OUT / 'PROMPT_45S_V01.txt'
    data = prompt.read_bytes()
    text = data.decode()
    assert len(text) < 4500 and len(data) < 4800
    assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2'}
    assert [(int(a), int(b)) for a,b in re.findall(r'^(\d+)-(\d+)s ', text, re.M)] == RANGES
    assert sum(b-a for a,b in RANGES) == 45
    assert all(RANGES[i][1] == RANGES[i+1][0] for i in range(len(RANGES)-1))
    assert all(t in text for t in ['Evenly matched', 'Mom laughs', 'calm', 'ANATOMICAL LEFT EYE', '天照！', 'なにっ!?', '幻術はもう効かない。見つけた。', 'STEEL EDGE', 'head separation', 'HARD CUTS'])
    assert 'PART 1' not in text and 'PART 2' not in text and 'frantic' not in text
    manifest = {
        'version': 'mom_kling_45s_final_v01',
        'status': 'proposta_preparada_nao_executada',
        'generations_requested_now': 1,
        'duration_requested_seconds': 45,
        'supersedes': 'mom_kling_2x45: usuario corrigiu a interpretacao de dois capitulos; fazer a luta completa agora.',
        'budget': {'free_attempts_reported_by_user': 2, 'free_attempts_planned_for_current_scene': 1, 'account_verified': False, 'agent_generations_submitted': 0},
        'images': images,
        'upload_roles': [{'file': i['file'], 'ui_option': 'As Reference'} for i in images],
        'settings': {'model_requested': 'Kling 4.5 Preview', 'mode': 'Reference', 'start_frame': None, 'end_frame': None, 'duration_seconds': 45, 'aspect_ratio': '16:9', 'resolution': 'Conferir a resolucao incluida no Generate Free; 480p foi observada na tela anterior.', 'generation_mode': 'Director se disponivel no Kling direto; Fast se houver seletor de Tempo.', 'camera': 'Montagem com cortes e continuidade de acao; nao One take.'},
        'prompt': {'file': prompt.name, 'characters': len(text), 'utf8_bytes': len(data), 'sha256': sha(data)},
        'shots': [{'start': a, 'end': b} for a,b in RANGES],
        'story_order': ['frente_a_frente', 'combate_parelho', 'evolucao_para_defender_e_contra_atacar', 'amaterasu_olho_esquerdo_queima_fios', 'mom_lanca_pesadelo', 'mom_ri_e_brinca_com_ele', 'ele_permanece_calmo_e_respira', 'brecha_descoberta_pela_atencao', 'espada_carregada_de_raio', 'decapitacao_real'],
        'explicit_user_requirements': ['Uma cena completa de 45 segundos agora.', 'Embate bem parelho.', 'Mom subestima, ri e brinca no reino dos pesadelos.', 'Ele mantem a calma para finalizar.', 'Forma evoluida, Amaterasu no olho esquerdo, respiracao encontra brecha, espada com raio decapita.'],
        'agent_proposals': ['Tempos e enquadramentos exatos.', 'Representacao visual da evolucao sem alterar identidade.', 'Pingo real e costura nas imagens como pista da brecha.', 'Tres falas japonesas e risada nao verbal.', 'Breve desfecho de cinzas e eletricidade apos o corte.'],
        'dialogue': [{'speaker': 'guerreiro', 'text': '天照！', 'range_seconds': [19, 22]}, {'speaker': 'Mom', 'text': 'なにっ!?', 'range_seconds': [33, 36]}, {'speaker': 'guerreiro', 'text': '幻術はもう効かない。見つけた。', 'range_seconds': [36, 40]}],
        'laughter': {'speaker': 'Mom', 'range_seconds': [25, 33], 'nonverbal': True, 'stops_when_breach_is_recognized': True},
        'escape_rule': 'Respiracao calma permite atencao ao real e leitura da brecha; nao um novo ataque ou explosao de Ki.',
        'eye_rule': 'Esquerdo anatomico, a direita de quem observa um rosto frontal.',
        'form_status': 'Proposta descritiva; mesma mascara, corpo, equipamentos; nenhuma nova ficha canonica aprovada.',
        'example_study': 'referencias/higgsfield_duelo_exemplo/ESTUDO.md',
        'new_generated_images': 0,
    }
    (OUT / 'MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    output = ROOT / 'Mom_Kling_45s_Final.zip'
    names = ['PROMPT_45S_V01.txt', 'DIRECAO.md', 'CONFIGURACAO.md', 'MANIFEST.json']
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'mom_kling_45s_final/' + item['file'])
        for name in names:
            z.write(OUT / name, 'mom_kling_45s_final/' + name)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for item in images:
            assert sha(z.read('mom_kling_45s_final/' + item['file'])) == item['sha256']
        for name in names:
            assert z.read('mom_kling_45s_final/' + name) == (OUT / name).read_bytes()
    print(f'Verified: ONE complete 45-second generation, {len(RANGES)} proposed shots, 2 exact approved images, balanced fight and laughter/calm/breach sequence; {len(text)} characters / {len(data)} bytes; ZIP {output.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
