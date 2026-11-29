#include <stdio.h>
static unsigned checksum(const unsigned char *p) {
    unsigned sum = 0;
    while (*p) sum = (sum + *p++) % 256u;
    return sum;
}
int main(void) {
    printf("lab checksum: %u\n", checksum((const unsigned char *)"portfolio"));
    return 0;
}
