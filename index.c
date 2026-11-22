#include <stdio.h>

int main() {
    int num;
    int i;

    printf("Enter a number: ");
    scanf("%d", &num);

    if (num <= 1) {
        printf("Not Prime");
    }
    else {
        for (i = 2; i < num; i++) {
            if (num % i == 0) {
                printf("Not Prime");
                break;
            }
        }

        if (i == num) {
            printf("Prime");
        }
    }

    return 0;
}