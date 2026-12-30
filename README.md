# Super Trunfo

O jogo de cartas, no terminal. Dá para jogar contra o computador ou em dois, com três baralhos: carros, animais e dinossauros.

```
Rodada 1
Vez de Ana
Nome : Bugatti Chiron
Velocidade (km/h) : 420
Economia (km/l) : 4
Ano : 2016
Digite 1 para Velocidade (km/h)
Digite 2 para Economia (km/l)
Digite 3 para Ano
Atributo: 1

Ana -> Bugatti Chiron : 420
Beto -> Ferrari F40 : 324
Ana ganhou a rodada
```

```bash
python super_trunfo.py
python -m unittest -v
```

## Regras

- Cada jogador começa com quatro cartas. Quem está na vez escolhe o atributo, e o maior valor leva as duas.
- Em caso de empate, as cartas vão para um monte, que fica com quem vencer a próxima rodada.
- O jogo acaba quando alguém fica sem cartas. A vitória entra no `ranking.txt`.

## Criar um baralho

As cartas são arquivos de texto em `cartas/`, então não precisa mexer no código:

1. Crie um arquivo com os atributos na primeira linha e uma carta por linha, tudo separado por `;`.
2. Acrescente uma linha em `temas.txt` com número, nome e arquivo.

```
Nome;Altura (m);Peso (kg);Velocidade (km/h)
Velociraptor;1;15;60
```

Os valores precisam ser números inteiros.
