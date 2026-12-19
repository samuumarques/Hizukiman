# O Falso Santuário

Curta de terror folclórico japonês de 45 segundos, dirigido por Samuel Marques. Preparação visual para animação no Higgsfield com Kling como modelo pretendido.

- `production/DIRECAO_ATUAL.md`: decisões, aprovações e plano narrativo.
- `production/assets/`: arquivos de imagens arquivados, incluindo histórico em subpasta.
- `production/originais_transferidos/`: pacote inicial preservado como histórico.
- `production/ACERVO_VERIFICADO.json`: arquivos realmente disponíveis, dimensões, integridade e pendências.
- `production/ENCENACAO_V03.md`: proposta de coreografia e continuidade.
- `production/QUADROS_COMBATE.md`: composição dos quadros ainda não gerados.
- `AGENTS.md`: instrução permanente de arquivamento e commits para cada entrega.

O acervo ainda é parcial. O reenvio de nove imagens na conversa mostrou as quatro artes que faltavam, mas não forneceu arquivos locais nem identificadores baixáveis às ferramentas. Não estão marcadas como arquivadas. As cinco demais imagens desse reenvio já possuem arquivos locais correspondentes; o histórico de Mom também foi preservado.

Para verificar o acervo: `python tools/archive_image.py --refresh` (requer Pillow, disponível no ambiente atual).

Para arquivar um novo arquivo, sem alterar seus bytes:

```sh
python tools/archive_image.py CAMINHO_ORIGEM NOME_DESCRITIVO.png --status proposta
```

Em seguida conferir e registrar os novos arquivos em commit. A exibição no chat não confirma arquivamento. Commit local e envio ao GitHub são etapas distintas: verificar ambos antes de relatar backup remoto.
