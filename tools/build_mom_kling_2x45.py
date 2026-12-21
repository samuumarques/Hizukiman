#!/usr/bin/env python3
"""Package the two existing character references and sequential Kling prompts."""
import hashlib
import json
import math
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / 'production'
OUT = PROD / 'mom_kling_2x45'
EXAMPLE = PROD / 'referencias/higgsfield_duelo_exemplo'
SOURCES = [
    ('assets/CHAR_02_capa_aprovada.png', 'Identidade do guerreiro com capa; preservar detalhes anatomicos.'),
    ('assets/MOM_duas_formas_aprovadas.png', 'Apenas Mom revelada, figura a direita; exatamente seis bracos.'),
]
PARTS = [
    ('PARTE_01_45S_PROMPT.txt', [(0, 3), (3, 7), (7, 12), (12, 15), (15, 19), (19, 23), (23, 27), (27, 31), (31, 34), (34, 39), (39, 42), (42, 45)]),
    ('PARTE_02_45S_PROMPT_BASE.txt', [(0, 3), (3, 7), (7, 11), (11, 15), (15, 18), (18, 20), (20, 24), (24, 27), (27, 32), (32, 36), (36, 40), (40, 45)]),
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    inventory = json.loads((PROD / 'ACERVO_VERIFICADO.json').read_text())
    known = {i['arquivo']: i for i in inventory['imagens_locais_verificadas']}
    images = []
    for slot, (source, role) in enumerate(SOURCES, 1):
        payload = (PROD / source).read_bytes()
        assert digest(payload) == known[source]['sha256']
        images.append({'slot': slot, 'file': f'image{slot}.png', 'token': f'@image{slot}', 'source': source, 'role': role, 'sha256': digest(payload)})
    parts = []
    for index, (name, ranges) in enumerate(PARTS, 1):
        payload = (OUT / name).read_bytes()
        text = payload.decode('utf-8')
        assert len(text) < 4500 and len(payload) < 4800
        assert set(re.findall(r'@image\d+', text)) == {'@image1', '@image2'}
        assert 'HARD CUTS' in text and '45-second' in text
        assert math.isclose(sum(b-a for a, b in ranges), 45)
        assert ranges[0][0] == 0 and ranges[-1][1] == 45
        assert all(ranges[i][1] == ranges[i+1][0] for i in range(len(ranges)-1))
        found = [(int(a), int(b)) for a,b in re.findall(r'^(\d+)-(\d+)s ', text, re.M)]
        assert found == ranges
        parts.append({'part': index, 'file': name, 'duration_requested_seconds': 45, 'characters': len(text), 'utf8_bytes': len(payload), 'sha256': digest(payload), 'shots': [{'start': a, 'end': b} for a,b in ranges], 'execution_status': 'nao_executado', 'ready_for_copy_after_ui_checks': index == 1, 'requires_review_of_actual_part1_ending': index == 2})
    assert '火遁・豪火球の術！' in (OUT / PARTS[0][0]).read_text()
    assert '雷切！' in (OUT / PARTS[0][0]).read_text()
    text2 = (OUT / PARTS[1][0]).read_text()
    assert all(t in text2 for t in ['なにっ!?', '幻術はもう効かない。見つけた。', '天照！', 'ANATOMICAL LEFT EYE'])
    example_manifest = json.loads((EXAMPLE / 'manifest.json').read_text())
    assert digest((EXAMPLE / example_manifest['prompt_original']).read_bytes()) == example_manifest['sha256']
    assert digest((EXAMPLE / example_manifest['video']['file']).read_bytes()) == example_manifest['video']['sha256']
    manifest = {
        'version': 'mom_kling_2x45_v01',
        'status': 'proposta_preparada_sem_submissao',
        'requested_arc': 'Luta final mais longa, evolucao de forma, Amaterasu no olho esquerdo e desfecho ganho em combate.',
        'proposed_total_seconds': 90,
        'budget': {'user_report': 'Duas geracoes gratuitas de 45 segundos no Kling.', 'account_verified': False, 'agent_generations_submitted': 0},
        'settings': {'model_requested': 'Kling 4.5 Preview', 'input_mode': 'Reference', 'start_frame': None, 'end_frame': None, 'duration_each_seconds': 45, 'aspect_ratio_proposed': '16:9', 'resolution': 'Conferir qual resolucao esta coberta pela geracao gratis; 480p foi vista no fluxo anterior.', 'generation_mode': 'Director se ainda oferecido no Kling direto; multiplos planos.', 'pace': 'FAST no texto; usar Fast se houver seletor de Tempo. Nao usar One take.'},
        'images': images,
        'upload_roles': [{'file': i['file'], 'ui_option': 'As Reference'} for i in images],
        'reference_label_check_required': True,
        'example': {'url': example_manifest['shared_url'], 'directory': EXAMPLE.relative_to(PROD).as_posix(), 'prompt_sha256': example_manifest['sha256'], 'video_sha256': example_manifest['video']['sha256'], 'video_is_screen_recording': True, 'recording_seconds': 24.366633, 'player_film_seconds': 15, 'audio_reviewed': False, 'visual_review': 'Amostras de 0,5 s e detalhes de combate de 0,25 s; estudo comparativo escrito.'},
        'continuity_base': 'renders/mom_01/original.mp4, aceito; Mom ainda viva depois dos dragoes. Nao continuar o teste curto rejeitado com entidade ja desfeita.',
        'form_status': 'Proposta descritiva sem novo redesenho ou nome canonico; mesma identidade, Ki, tatuagem/fissuras luminosas, olho esquerdo vermelho.',
        'left_eye_rule': 'Esquerdo anatomico; a direita de quem ve o rosto frontalmente.',
        'parts': parts,
        'part2_gate': 'Receber, arquivar e revisar parte 1; adaptar pose, posicoes, equipamento e forma reais antes da segunda geracao.',
        'continuity_frame_optional_later': 'So adicionar quadro real da parte 1 como terceira referencia depois de extrair, verificar e atualizar papeis e tokens do prompt.',
        'new_generated_images': 0,
    }
    (OUT / 'MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    zip_path = ROOT / 'Mom_Kling_2x45.zip'
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for item in images:
            z.write(PROD / item['source'], 'mom_kling_2x45/' + item['file'])
        for name in [PARTS[0][0], PARTS[1][0], 'DIRECAO.md', 'CONFIGURACAO.md', 'MANIFEST.json']:
            z.write(OUT / name, 'mom_kling_2x45/' + name)
        z.write(EXAMPLE / 'ESTUDO.md', 'mom_kling_2x45/ESTUDO_DO_EXEMPLO.md')
    with zipfile.ZipFile(zip_path) as z:
        assert z.testzip() is None
        for item in images:
            assert digest(z.read('mom_kling_2x45/' + item['file'])) == item['sha256']
        for part in parts:
            assert z.read('mom_kling_2x45/' + part['file']) == (OUT / part['file']).read_bytes()
    print('Verified: 2 unchanged reference images; 2 prompts below 4500 characters; 12 shots per 45-second part; original example prompt/video hashes; ZIP integrity.')
    for part in parts:
        print(f"Part {part['part']}: {part['characters']} characters, {part['utf8_bytes']} bytes.")
    print(f'Package: {zip_path}, {zip_path.stat().st_size} bytes.')


if __name__ == '__main__':
    main()
