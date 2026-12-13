/* Alunos fictícios: n.º de processo, nome, turma, género, activo */
var alunos = [
  ["2026/0142", "Mateus Kiala Domingos", "INF-10A-M", "M", 1],
  ["2026/0143", "Luzia Fernandes Cambuta", "INF-10A-M", "F", 1],
  ["2026/0098", "Tomás Ngola Gaspar", "INF-11A-M", "M", 1],
  ["2026/0101", "Joana Mendes Calunga", "INF-11A-M", "F", 1],
  ["2026/0117", "Rui Manuel Bumba", "ELE-10B-T", "M", 1],
  ["2026/0120", "Esperança Lutonadio", "ELE-10B-T", "F", 0],
  ["2025/0211", "Cláudia Teixeira Xavier", "MEC-12A-T", "F", 1],
  ["2025/0214", "Domingos Pedro Sebastião", "MEC-12A-T", "M", 1]
];
/* Edições e remoções feitas pela Direcção neste navegador */
alunos = JSON.parse(localStorage.getItem("cd-alunos") || "null") || alunos;
/* Ocorrências por n.º de processo: data, tipo, gravidade, medida, estado */
var situacoes = {
  "2026/0142": [["10/12/2026", "Agressão verbal", "Grave", "Trabalho de reflexão", "Por cumprir", "17/12/2026"], ["12/11/2026", "Atraso", "Leve", "Advertência verbal", "Cumprida"]],
  "2026/0143": [["08/12/2026", "Atraso", "Leve", "Advertência verbal", "Cumprida"]],
  "2026/0098": [["03/12/2026", "Uso indevido de telemóvel", "Leve", "Aviso", "Cumprida"]],
  "2026/0117": [["10/12/2026", "Agressão verbal", "Grave", "Apoio à biblioteca", "Em atraso"]]
};
