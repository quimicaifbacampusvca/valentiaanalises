// Amostra fictícia, sem textos ou personagens de manuscritos.
#let fonte = sys.inputs.at("font", default: "Liberation Serif")
#let espelhado = sys.inputs.at("margins", default: "mirror") == "mirror"
#let margens = if espelhado {
  (inside: 22mm, outside: 17mm, top: 18mm, bottom: 20mm)
} else {
  (left: 22mm, right: 17mm, top: 18mm, bottom: 20mm)
}
#set page(width: 140mm, height: 210mm, margin: margens, binding: left,
  numbering: "1", number-align: center + bottom)
#set text(font: fonte, size: 12pt, lang: "pt")
#set par(justify: true, leading: 0.55em, spacing: 0.55em,
  first-line-indent: (amount: 15pt, all: true))

#align(center)[#text(size: 15pt, weight: "bold")[Prova editorial]]
#v(8pt)

#let amostra = [
  Esta é uma amostra de composição tipográfica, criada exclusivamente para o laboratório. A disposição das palavras permite observar os espaços entre as linhas, a distribuição dos parágrafos, a presença dos acentos e o equilíbrio entre a área impressa e as margens da página.

  Em um livro aberto, a região próxima à encadernação precisa de espaço suficiente para que o texto possa ser lido sem que o leitor tenha de forçar a abertura das folhas. As margens das páginas pares e ímpares devem respeitar a posição de cada folha no volume.

  — É possível comparar as duas propostas?
  
  — Sim. A mesma sequência de letras, palavras e frases aparece nas duas versões, permitindo perceber quais diferenças são introduzidas pela configuração do papel e quais dependem da fonte escolhida.

  A avaliação considera também caracteres de diferentes alturas e larguras: atenção, organização, memória, tipografia, informação, impressão e publicação. A escolha definitiva deve levar em conta o conforto de leitura em páginas sucessivas.
]
#for i in range(6) [
  #amostra
  #parbreak()
]
