
#include <stdio.h>
#include <string.h>

#define MAX 100

int N;
char data[MAX];
char check_value[MAX];
char gen_poly[MAX];
int data_length, i, j;

void XOR()
{
    for (j = 1; j < N; j++)
    {
        check_value[j] =
            (check_value[j] == gen_poly[j]) ? '0' : '1';
    }
}

void crc()
{
    for (i = 0; i < N; i++)
        check_value[i] = data[i];

    do
    {
        if (check_value[0] == '1')
            XOR();

        for (j = 0; j < N - 1; j++)
            check_value[j] = check_value[j + 1];

        check_value[j] = data[i++];

    } while (i <= data_length + N - 1);
}

void receiver()
{
    printf("\nEnter the data received: ");
    scanf("%s", data);

    printf("Data received: %s\n", data);

    crc();

    for (i = 0; (i < N - 1) && (check_value[i] != '1'); i++);

    if (i < N - 1)
        printf("Error detected\n");
    else
        printf("No error detected\n");
}

int main()
{
    printf("Enter data to be transmitted: ");
    scanf("%s", data);

    printf("Enter the generating polynomial: ");
    scanf("%s", gen_poly);

    data_length = strlen(data);
    N = strlen(gen_poly);

    for (i = data_length; i < data_length + N - 1; i++)
        data[i] = '0';

    data[data_length + N - 1] = '\0';

    printf("\nData padded with N-1 zeros: %s", data);

    crc();

    check_value[N - 1] = '\0';

    printf("\nCRC or check value is: %s", check_value);

    for (i = data_length; i < data_length + N - 1; i++)
        data[i] = check_value[i - data_length];

    data[data_length + N - 1] = '\0';

    printf("\nFinal data to be sent: %s", data);

    receiver();

    return 0;
}
