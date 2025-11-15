#include <stdio.h>

void update(int *a, int *b) {
    int temp_a = *a;
    int temp_b = *b;
    *a = temp_a + temp_b;
    // ngejumlahin
    *b = temp_a - temp_b;          
    // ngurangin

    // absolute value (nilai mutlak)
    if (*b < 0) {                 
        *b = -*b;
    }
}

int main() {
    int a, b;
    int *pa = &a, *pb = &b;

    scanf("%d %d", &a, &b);
    update(pa, pb);
    printf("%d\n%d", a, b);

    return 0;
}
