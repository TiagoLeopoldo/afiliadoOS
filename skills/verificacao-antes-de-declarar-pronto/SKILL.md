# Verificação antes de declarar pronto

## 1. Monte a lista a partir do pedido e da superfície

- Extraia cada item do pedido do operador, das decisões aprovadas (`config/decisoes-vigentes.md`) e das correções anteriores antes de executar ou auditar. Trate cada requisito numerado como um item separado.
- Acrescente os elementos nativos de cada superfície envolvida, mesmo quando não foram citados explicitamente. Em perfil e canal, inclua foto, capa, nome, usuário (`@handle`), bio, título exibido do link, destino do link, boas-vindas, conteúdo fixado e vínculo entre canais.
- Acrescente o caminho de quem chega de fora: como a pessoa encontra cada canal a partir dos outros, o que vê primeiro e onde o clique leva.
- Separe na lista o que já foi aprovado, o que é proposta e o que depende de decisão. Nunca conte proposta como item concluído.

## 2. Confira no resultado real, não apenas no retorno da ferramenta

- Abra o resultado como o público o vê depois de cada configuração ou entrega. Retorno de sucesso da API ou comando não prova que o item aparece correto na tela.
- Confira visualmente capa, foto, bio, quebra de linha, título do link e posição de cada texto no layout real de cada canal. Não copie o mesmo texto para superfícies com layouts diferentes sem conferir o encaixe.
- Clique em cada link publicado e confirme o destino final, inclusive em largura de celular.
- Reabra documento, planilha ou página HTML na versão renderizada que o operador vai abrir. Confira fórmulas, ausência de colisão de ranges e paridade entre arquivos.
- Assista e ouça a peça de vídeo ou áudio inteira antes de apresentar (usando `qa_denso.py` e `relatorio-qa.json`). Confira sincronia entre voz, texto na tela e imagem, legibilidade, área segura da interface, consistência da âncora visual e **fidelidade estrita do produto exibido contra a variação exata do anúncio (nunca aceitar objeto genérico)**.
- Compare a entrega com o padrão aprovado. Reprove e corrija antes de entregar se estiver genérica, abaixo do padrão ou violar qualquer trava de compliance ou sanitização.

## 3. Relate item a item, sem inflar o resultado

- Relate cada item da lista como **Conferido**, **Faltando** ou **Não verificável**, com a evidência exata do que foi observado. Nunca use "tudo pronto", "completo" ou "auditado" quando qualquer item estiver pendente ou sem conferência.
- Liste as lacunas restantes com o motivo, o que destrava cada uma e quem precisa agir.
- Diga explicitamente o que não foi possível verificar e por quê (falta de acesso, permissão, login ou ferramenta ausente no ambiente é lacuna relatada, nunca presumida como certa).
- Se o operador apontar um item que passou despercebido, reconheça o erro, corrija e refaça a conferência da lista inteira daquela superfície antes de declarar o estado novamente.
