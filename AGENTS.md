# Continuidade e arquivamento obrigatório

Samuel autorizou guardar todas as imagens e decisões deste projeto, incluindo no Git. O arquivamento faz parte da entrega de cada nova imagem.

- Antes de qualquer trabalho, ler `production/DIRECAO_ATUAL.md`, `production/CORRECAO_V05.md` e `production/ACERVO_VERIFICADO.json`. V04 é histórico: não enviar novamente sem aplicar as correções atuais. Todos os sete morrem antes da subida a Mom; espada e Raikiri são letais; os dois anúncios de técnica são obrigatórios.
- Para a luta contra Mom, usar o prompt `production/MOM_45S_PROMPT_COMPACTO_V02.txt` (4.029 caracteres; versão longa foi truncada na interface por volta de 5.000) e consultar `production/LUTA_MOM.md`: Fast é escolha expressa; manter Katon e Raikiri e suas falas; arco com poder espiritual inspirado em Hanzo e fala “Ryuga waga teki wo kurau!”. Cena separada da luta dos guardiões, com seleção própria de seis imagens existentes. Não confundir essa seleção com os dez slots da V05 dos aldeões.
- Samuel confirmou que as artes estão corretas. Na V05 manter as mesmas dez imagens e a ordem da V04; corrigir apenas o prompt. Estilo: anime 2D dos anos 90, traço e acabamento modernos, animação/atuação/câmera mais cinematográficas. Não redesenhar ou reorganizar imagens sem nova solicitação.
- Imediatamente após gerar ou receber uma imagem, localizar ou baixar o arquivo original e copiá-lo para `production/assets/`, com nome descritivo. Preservar os bytes e o arquivo de origem; não recriar, redimensionar ou substituir uma arte aprovada para arquivar.
- Usar `python tools/archive_image.py CAMINHO NOME.png --status aprovado|proposta|historico` para verificar a imagem, arquivar e atualizar o inventário. Para inventariar os arquivos já salvos: `python tools/archive_image.py --refresh`.
- Conferir dimensões, integridade e SHA-256 no inventário. Não chamar uma imagem de salva apenas porque foi exibida no chat ou porque uma ferramenta informou um caminho não verificado.
- Se o retorno da geração incluir dados de imagem, persistir os dados enquanto estiverem disponíveis. Se a ferramenta expuser só a imagem na conversa, sem arquivo ou identificador baixável, informar a limitação imediatamente, antes de criar outras imagens. Nunca deixar a pendência escondida por vários turnos.
- Atualizar decisões e aprovações sem confundir proposta com aprovação. Registrar em commit os novos arquivos de imagem e documentos a cada entrega; enviar ao remoto autorizado quando disponível, preservando erros de acesso e sem force push.
- Se uma imagem recebida não tiver arquivo acessível, registrar explicitamente no inventário e interromper apenas trabalhos que dependam dela. Não afirmar que o Git ou o histórico do chat a arquivaram automaticamente.
- Não gerar novas versões para substituir silenciosamente os arquivos ausentes. Não usar os conceitos antigos rejeitados como substitutos dos aprovados.
- O usuário autorizou arquivamento e continuidade da preparação visual. Execução de vídeo e gastos no Higgsfield precisam de parâmetros, custo e autorização específica.

Este workspace já é isolado. Usar o checkout existente; não criar worktrees sem solicitação.
