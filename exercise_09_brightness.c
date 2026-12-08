#include <errno.h>
#include <limits.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Clamp results to the valid 8-bit pixel range. */
static unsigned char brighten(unsigned char pixel, int amount) {
    int value = (int)pixel + amount;
    return (unsigned char)(value > 255 ? 255 : value);
}

int main(int argc, char **argv) {
    int size = 10000;
    const int amount = 30;
    if (argc > 2) {
        fprintf(stderr, "Usage: %s [matrix_size]\n", argv[0]);
        return 1;
    }
    if (argc == 2) {
        char *end;
        errno = 0;
        long parsed = strtol(argv[1], &end, 10);
        if (errno || *end || end == argv[1] || parsed <= 0 || parsed > INT_MAX) {
            fprintf(stderr, "Matrix size must be a positive integer.\n");
            return 1;
        }
        size = (int)parsed;
    }
    if ((size_t)size > SIZE_MAX / (size_t)size) {
        fprintf(stderr, "Matrix size is too large.\n");
        return 1;
    }
    size_t count = (size_t)size * (size_t)size;
    unsigned char *sequential = malloc(count);
    unsigned char *parallel = malloc(count);
    if (!sequential || !parallel) {
        fprintf(stderr, "Unable to allocate the matrices.\n");
        free(sequential);
        free(parallel);
        return 1;
    }
    srand(42);
    for (size_t k = 0; k < count; ++k) {
        sequential[k] = (unsigned char)(rand() % 256);
    }
    memcpy(parallel, sequential, count);

    double start = omp_get_wtime();
    for (int i = 0; i < size; ++i) {
        for (int j = 0; j < size; ++j) {
            size_t index = (size_t)i * (size_t)size + (size_t)j;
            sequential[index] = brighten(sequential[index], amount);
        }
    }
    double sequential_time = omp_get_wtime() - start;

    int i, j;
    start = omp_get_wtime();
    #pragma omp parallel for shared(parallel, size) private(i, j)
    for (i = 0; i < size; ++i) {
        for (j = 0; j < size; ++j) {
            size_t index = (size_t)i * (size_t)size + (size_t)j;
            parallel[index] = brighten(parallel[index], amount);
        }
    }
    double parallel_time = omp_get_wtime() - start;
    int equal = memcmp(sequential, parallel, count) == 0;
    printf("Matrix: %d x %d; brightness: +%d\n", size, size, amount);
    printf("Sequential: %.6f seconds\nParallel: %.6f seconds\n", sequential_time, parallel_time);
    printf("Results match: %s\n", equal ? "yes" : "no");
    if (parallel_time > 0.0) printf("Speedup: %.2fx\n", sequential_time / parallel_time);
    free(sequential);
    free(parallel);
    return equal ? 0 : 1;
}
