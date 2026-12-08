#include <math.h>
#include <omp.h>
#include <stdio.h>

int main(void) {
    const long long steps = 100000000LL;
    const double width = 1.0 / (double)steps;
    double sum = 0.0;
    double x;
    const double start = omp_get_wtime();

    /* Midpoint integration; reduction gives each thread a private subtotal. */
    #pragma omp parallel for private(x) reduction(+:sum)
    for (long long i = 0; i < steps; ++i) {
        x = ((double)i + 0.5) * width;
        sum += 4.0 / (1.0 + x * x);
    }

    const double pi = width * sum;
    printf("Pi: %.15f\n", pi);
    printf("Absolute error: %.3e\n", fabs(pi - acos(-1.0)));
    printf("Maximum threads: %d\n", omp_get_max_threads());
    printf("Elapsed time: %.6f seconds\n", omp_get_wtime() - start);
    return 0;
}
