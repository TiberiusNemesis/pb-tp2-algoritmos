# Algoritmos e programação paralela — TP2

Este projeto reúne os doze exercícios da atividade. O Dockerfile instala Python,
GCC com OpenMP e o editor VI.

Crie a imagem e inicie um contêiner a partir deste diretório:

```sh
docker build -t pb-tp2-algorithms .
docker run --rm -it --mount "type=bind,source=$PWD,target=/work" pb-tp2-algorithms
```

A pasta do projeto fica disponível dentro do contêiner. Assim, os resultados gerados
ficam salvos no computador. Execute os comandos abaixo no contêiner; para sair,
digite `exit`.

## Programas

| Exercício | Arquivo | Execução |
| --- | --- | --- |
| 1 | `exercise_01_pi.c` | `gcc -O2 -fopenmp exercise_01_pi.c -lm -o /tmp/tp2_pi`; execute `OMP_NUM_THREADS=1 /tmp/tp2_pi` e `OMP_NUM_THREADS=4 /tmp/tp2_pi` |
| 2 | `exercise_02_downloads.py` | `python3 exercise_02_downloads.py` |
| 3 | `exercise_03_quicksort.py` | `python3 exercise_03_quicksort.py` |
| 4 | `exercise_04_quickselect.py` | `python3 exercise_04_quickselect.py` |
| 5–6 | `exercise_05_06_editor.py` | `python3 exercise_05_06_editor.py` |
| 7 | `exercise_07_directory_size.py` | `python3 exercise_07_directory_size.py` |
| 8 | `exercise_08_ruler.py` | `python3 exercise_08_ruler.py 4` |
| 9 | `exercise_09_brightness.c` | `gcc -O2 -fopenmp exercise_09_brightness.c -o /tmp/tp2_brightness`; execute `OMP_NUM_THREADS=4 /tmp/tp2_brightness` |
| 10 | `exercise_10_vitals.py` | `python3 exercise_10_vitals.py` |
| 11–12 | `exercise_11_12_assembly.py` | `python3 exercise_11_12_assembly.py` |

O programa de brilho usa, por padrão, uma matriz de 10.000 × 10.000 pixels e
aproximadamente 200 MB de memória. Para uma verificação mais rápida, informe um
tamanho menor, como `/tmp/tp2_brightness 1000`.

No editor, as linhas começam em 1; a posição 0 representa o início do texto. Digite
um ponto sozinho para terminar a inserção. Os comandos são:

- `I [n]`: insere linhas após `n` ou após a linha atual.
- `E [i,f]`: exclui as linhas de `i` a `f` ou apenas a linha atual.
- `D i,f,p`: copia as linhas de `i` a `f` para depois de `p`.
- `L [i,f]`: lista as linhas de `i` a `f` ou todo o texto.
- `C arquivo[,n]`: carrega um arquivo após `n` ou após a linha atual.
- `S arquivo[,i,f]`: salva as linhas indicadas ou todo o texto.
- `A n`: altera a linha `n`.
- `F`: encerra o editor.

## Notas de implementação e desempenho

1. O programa aproxima π somando as áreas de 100 milhões de retângulos. Cada
   thread calcula uma soma parcial, e `reduction` combina os resultados. Para n
   retângulos e p threads, o trabalho é O(n) e o espaço auxiliar é O(p). A ordem
   das somas pode alterar os últimos dígitos. O ganho de velocidade depende da máquina.
2. Cada download é simulado por uma espera. As esperas acontecem ao mesmo tempo,
   e um arquivo rejeitado não impede os demais de terminar. Para n downloads,
   o armazenamento é O(n), e o tempo total fica próximo da maior espera.
3–4. Consulte `sorting_analysis.md` para os algoritmos, o experimento e a complexidade.
5–6. Cada linha aponta para a anterior e a próxima. Percorrer o texto leva O(n);
   inserir ou remover uma linha leva O(1) depois de localizá-la. Copiar ou listar
   k linhas custa O(k) depois de encontrá-las. O espaço é O(n), além do texto.
7. Cada entrada do dicionário é visitada uma vez: tempo O(n) e pilha de chamadas
   O(h) para n entradas e profundidade de aninhamento h. O exemplo fornecido soma
   5.965.
8. A régua possui 2^n intervalos e 2^n−1 marcas internas; a profundidade da recursão
   é n. Gerar os caracteres exibidos exige tempo e espaço de saída O(2^n).
9. Cada versão ajusta n² pixels: tempo e espaço O(n²). As duas usam a mesma
   imagem e seus resultados são comparados. O ganho de velocidade depende da
   memória e do custo de iniciar e coordenar as threads.
10. A fila limitada comporta no máximo 10 leituras. Cada inserção ou remoção custa
    O(1). Após 10 segundos, o produtor é cancelado, as leituras pendentes são
    processadas e um valor sentinela encerra o consumidor.
11–12. O estado recursivo é (linha, estação); a memoização evita repetir
    subproblemas, enquanto cada estado verifica todas as linhas anteriores possíveis.
    Com L linhas e n estações, existem O(L²n) transições. Esta implementação também
    copia tuplas de rotas, resultando em tempo O(L²n²) e armazenamento de rotas em
    cache O(Ln²) no pior caso. Sem memoização, a recursão cresce exponencialmente.
    A entrada gerada usa uma semente fixa, 20 estações e os intervalos solicitados.

## Situação da entrega

As medições de desempenho e os gráficos devem ser gerados novamente e revisados no
ambiente Docker. O arquivo compactado da atividade ainda não foi produzido nem enviado.
