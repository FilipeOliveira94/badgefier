// Interface strings of the question component, the share card, the exam room and review (#66), spread into STR in
// i18n.ts. Same keys and wording as STR in site/index.html.
export const ROOM = {
  en: {
    exam: 'Exam', simN: 'Simulation {n}', loadFail: "Couldn't load this page ({e}). Reload to try again.", close: 'Close',
    yes: 'Yes', no: 'No', correctIs: 'Correct: {v}', rightL: 'Right', wrongL: 'Wrong', partlyL: 'Partly right', notAns: 'Not answered',
    correctAns: 'Correct answer', yourAns: 'Your answer', studyL: 'Study:', tryL: 'Try:', source: 'Source',
    sourceOutline: 'Source (exam outline)', report: 'Report this question', verifiedL: 'verified {d}',
    selectTwo: 'Select two answers.', selectThree: 'Select three answers.',
    orderHint: 'Drag the items, or use the arrows, into the right order.', keepOrder: 'Use this order', correctOrder: 'Correct order: {o}',
    caseH: 'Case study: {k} (questions 1–{n})', curVer: 'Current version of this question',
    shareH: 'Share your result', shareP: 'A picture of this result for LinkedIn or anywhere else. Practice score, not an official one.',
    copyImg: 'Copy image', dlImg: 'Download PNG', imgCopied: 'Image copied.',
    imgBlocked: 'Copy blocked: right-click the image to copy or save it.', postLi: 'Post to LinkedIn',
    liText: 'I scored {p}% on a {c} ({n}) practice exam on Badgefier. Practice score, not an official result.',
    liDl: 'Image downloaded: attach it to the LinkedIn post.', liCopied: 'Image copied: paste it into the LinkedIn post (Ctrl/Cmd+V).',
  },
  pt: {
    exam: 'Simulado', simN: 'Simulação {n}', loadFail: 'Não foi possível carregar esta página ({e}). Recarregue para tentar de novo.', close: 'Fechar',
    yes: 'Sim', no: 'Não', correctIs: 'Correta: {v}', rightL: 'Certa', wrongL: 'Errada', partlyL: 'Parcialmente certa', notAns: 'Não respondida',
    correctAns: 'Resposta correta', yourAns: 'Sua resposta', studyL: 'Estude:', tryL: 'Pratique:', source: 'Fonte',
    sourceOutline: 'Fonte (guia da prova)', report: 'Reportar esta questão', verifiedL: 'verificada em {d}',
    selectTwo: 'Selecione duas respostas.', selectThree: 'Selecione três respostas.',
    orderHint: 'Arraste os itens, ou use as setas, até a ordem certa.', keepOrder: 'Usar esta ordem', correctOrder: 'Ordem correta: {o}',
    caseH: 'Estudo de caso: {k} (questões 1–{n})', curVer: 'Versão atual desta questão',
    shareH: 'Compartilhe seu resultado', shareP: 'Uma imagem deste resultado para o LinkedIn ou onde quiser. Nota de prática, não oficial.',
    copyImg: 'Copiar imagem', dlImg: 'Baixar PNG', imgCopied: 'Imagem copiada.',
    imgBlocked: 'Cópia bloqueada: clique com o botão direito na imagem para copiar ou salvar.', postLi: 'Publicar no LinkedIn',
    liText: 'Fiz {p}% em um simulado de {c} ({n}) no Badgefier. Nota de prática, não oficial.',
    liDl: 'Imagem baixada: anexe ao post do LinkedIn.', liCopied: 'Imagem copiada: cole no post do LinkedIn (Ctrl/Cmd+V).',
  },
} as const;
