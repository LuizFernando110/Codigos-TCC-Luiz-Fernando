VAR vida = 100

VAR ouro = 50
VAR nome = "Viajante" // Ink não possui input nativo de texto
VAR tem_chave = false
LIST inventario = mapa // Ink usa LIST ao invés de Arrays tradicionais
VAR pocoes = 0
VAR tentativas = 3
VAR apelido_favorito = "Guerreiro" // Ink não tem arrays indexáveis

-> start

=== start ===
✨ O Legado da Névoa

A vila de Alvorada dorme sob uma névoa que nenhum morador consegue atravessar.
Dizem que além dela existe um antigo legado perigosamente brilhante.

# IMAGE: vilarejo.png

O conselho da vila está reunido. Três caminhos se abrem:

* [Entrar na taverna]
    ~ ouro -= 10
    # SOUND: porta
    -> taverna
* [Atravessar a floresta]
    # SOUND: vento
    -> floresta
* [Visitar as opções]
    -> opcoes

=== taverna ===
A Taverna do Gato Esquecido

O cheiro de hidromel toma conta do salão.

{
- ouro >= 20:
    Você pode pagar uma rodada de hidromel.
    * [Beber hidromel]
        ~ ouro -= 20
        ~ vida += 15
        # SOUND: taverna
        -> taverna
    * [Comprar poção]
        ~ ouro -= 30
        ~ pocoes += 1
        -> mercado
- ouro >= 10:
    Você quase não tem ouro, mas ainda pode contar uma história em troca de uma sopa.
    * [Contar uma história]
        ~ vida += 10
        -> taverna
- else:
    O taverneiro balança a cabeça. Seu bolso está vazio.
    * [Pedir encarecidamente]
        ~ vida -= 5
        -> taverna
}

Ouve-se um sussurro sobre a chave da névoa.

+ [Escutar o sussurro]
    Você ouve falar de um mapa escondido na floresta...
    -> taverna
+ [Ler o pergaminho dobrado]
    -> carta
* [Sair para a floresta]
    -> floresta

=== floresta ===
A Floresta da Névoa

Árvores tortas formam um teto denso. A névoa aqui é espessa.

-> loop_tentativas

= loop_tentativas
// Ink não tem 'while'. Usa-se recursão de stitches:
{tentativas > 0:
    Você procura uma saída... {tentativas} tentativa(s) restante(s).
    ~ tentativas -= 1
    -> loop_tentativas
}

Você encontra uma clareira com um baú de pedra.

+ [Abrir o baú]
    ~ ouro += 25
    ~ inventario += mapa
    Você abriu o baú!
    -> floresta
+ [Examinar a fenda escura]
    -> caverna
* [Voltar à vila]
    -> start

=== carta ===
O Pergaminho Dobrado

"Quem segue a névoa sem a chave nunca mais volta."

* [Voltar] -> taverna

=== caverna ===
A Fenda Negra

A fenda engole a luz. Lá dentro, um portão trancado impede o avanço.

{tem_chave:
    A chave gira na fechadura com um clique seco. ✨
    * [Entrar no salão do legado] -> fim
- else:
    O portão é maciço e sem fechadura aparente.
    // Simulação manual de loop for com break
    Você tenta forçar o portão... 1
    Você tenta forçar o portão... 2
    Sem a chave, não há passagem. 😢
    * [Recomeçar do começo] -> start
}

=== opcoes ===
Opções
// Ink não permite digitar texto livre nem checkboxes nativos.
// Apenas escolhas predefinidas:
Como {nome} prefere caminhar?

* [Escolher apelido: Guerreiro]
    ~ apelido_favorito = "Guerreiro"
    -> opcoes
* [Escolher apelido: Sombra]
    ~ apelido_favorito = "Sombra"
    -> opcoes
* [Ajustar sorte (+50 Ouro)]
    ~ ouro += 50
    -> opcoes
* [Voltar para a vila]
    -> start

=== mercado ===
Mercado da Feira

Uma banca ambulante brilha com frascos coloridos.

* [Comprar poção]
    ~ ouro -= 30
    ~ pocoes += 1
    -> mercado
* [Ir para a floresta]
    -> floresta

=== fim ===
🏆 O Salão do Legado

No centro da câmara, um artefato flutua acima de um altar.

Sua jornada em números:
- Vida final: {vida}
- Ouro final: {ouro}
- Poções: {pocoes}
- Apelido favorito: {apelido_favorito}

{
- vida > 50 and ouro >= 50:
    Você termina a lenda como uma figura iluminada. 👍
- vida > 0:
    Vivo, ainda que no limite — a lenda continua. 😊
- else:
    A névoa o envolve por último... 😢
}
-> END

