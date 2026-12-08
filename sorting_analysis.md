# Análise do QuickSort e do QuickSelect

Os dois algoritmos escolhem um pivô aleatório e dividem a lista em três grupos:
valores menores, iguais e maiores que ele. Assim, os valores repetidos não
precisam ser processados várias vezes. A semente do gerador aleatório é fixa,
para reproduzir as entradas e escolhas de pivôs. Os tempos podem variar entre
execuções e computadores.

## QuickSort

O QuickSort divide a lista e ordena os grupos menores e maiores que o pivô. Para
valores distintos, a recorrência é `T(n) = T(k) + T(n-k-1) + Theta(n)`, em que
`k` é a quantidade de elementos menores que o pivô. O último termo representa
o trabalho de percorrer e dividir a lista.

Quando as divisões são equilibradas, o tempo é `Theta(n log n)`. Com pivôs
aleatórios e valores distintos, esse também é o tempo esperado. No pior caso,
escolhas repetidas de pivôs extremos levam a `Theta(n^2)`. Se todos os valores
forem iguais, a divisão em três grupos termina em `Theta(n)`.

O algoritmo altera a lista original. Ele usa recursão apenas no menor grupo e
percorre o maior de forma iterativa. Isso limita a pilha de chamadas a
`O(log n)`, mesmo quando as divisões são desequilibradas.

## QuickSelect

O QuickSelect encontra o elemento que ficaria na posição solicitada se a lista
estivesse ordenada. A contagem das posições começa em zero. Após cada divisão,
ele continua apenas no grupo que contém a posição procurada. Se a posição cair
no grupo igual ao pivô, o algoritmo termina. A lista original é alterada.

Mesmo no melhor caso, é preciso percorrer a lista uma vez, com custo `Theta(n)`.
Para valores distintos e pivôs aleatórios, o tempo esperado também é `Theta(n)`.
No pior caso, quando apenas um elemento é descartado por vez, o tempo é
`Theta(n^2)`. Como a implementação é iterativa, usa espaço auxiliar `O(1)`.

## Método e resultados observados

Os testes usam listas de 25 a 1000 elementos, aumentando de 25 em 25. Para cada
tamanho, são geradas 50 listas de números inteiros aleatórios. No QuickSelect,
a posição procurada também é escolhida aleatoriamente. O tempo apresentado é a
mediana das 50 medições, feitas com `time.perf_counter_ns()`.

O tempo inclui a escolha dos pivôs e a divisão da lista. A criação das entradas
e a verificação do resultado com `sorted` ficam fora da medição. Os tempos e
gráficos são salvos em CSV e SVG na pasta `results/`. Para repeti-los, execute:

```sh
python3 exercise_03_quicksort.py --repetitions 50 --output-dir results
python3 exercise_04_quickselect.py --repetitions 50 --output-dir results
```

As medições foram feitas sequencialmente com Python 3.10.0 em Darwin arm64,
fora do contêiner Docker. Com 500 e 1000 elementos, o QuickSort levou 0,7976 ms
e 1,7372 ms, respectivamente: o tempo aumentou cerca de 2,18 vezes. Para esse
mesmo aumento da entrada, a função `n log n` prevê um fator próximo de 2,22.

O QuickSelect levou 0,1747 ms e 0,3287 ms, um aumento de 1,88 vez, próximo do
fator 2 esperado para crescimento linear. Os resultados são compatíveis com as
complexidades esperadas, mas não as comprovam. O tamanho das listas, os pivôs
escolhidos e as condições do computador influenciam os tempos. Para medições no
ambiente de entrega, repita os testes no contêiner Docker.
