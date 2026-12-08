
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#define NO_OF_PACKETS 10

int arrand(int a)
{
    int rn = (rand() % 10) % a;
    return (rn == 0) ? 1 : rn;
}

int main()
{
    int packet_size[NO_OF_PACKETS];
    int i, clk, b_size, o_rate;
    int p_sz_rm = 0, p_time, op;

    // Generate random packet sizes
    for (i = 0; i < NO_OF_PACKETS; i++)
    {
        packet_size[i] = arrand(6) * 10;
    }

    // Display packet sizes
    for (i = 0; i < NO_OF_PACKETS; i++)
    {
        printf("\nPacket[%d]: %d bytes",
               i, packet_size[i]);
    }

    printf("\nEnter the output rate: ");
    scanf("%d", &o_rate);

    printf("Enter the bucket size: ");
    scanf("%d", &b_size);

    for (i = 0; i < NO_OF_PACKETS; i++)
    {
        if ((packet_size[i] + p_sz_rm) > b_size)
        {
            if (packet_size[i] > b_size)
            {
                printf("\nIncoming packet size is greater");
                printf(" than bucket capacity - Packet rejected");
            }
            else
            {
                printf("\nBucket capacity exceeded - Packet rejected");
            }
        }
        else
        {
            p_sz_rm += packet_size[i];

            printf("\nIncoming packet size: %d",
                   packet_size[i]);

            printf("\nBytes remaining to transmit: %d",
                   p_sz_rm);

            p_time = arrand(4) * 10;

            printf("\nTime left for transmission: %d units",
                   p_time);

            for (clk = 10; clk <= p_time; clk += 10)
            {
                sleep(1);

                if (p_sz_rm > 0)
                {
                    if (p_sz_rm <= o_rate)
                    {
                        op = p_sz_rm;
                        p_sz_rm = 0;
                    }
                    else
                    {
                        op = o_rate;
                        p_sz_rm -= o_rate;
                    }

                    printf("\nPackets of size %d transmitted", op);

                    printf("\nBytes remaining to transmit: %d",
                           p_sz_rm);
                }
                else
                {
                    printf("\nTime left for transmission: %d units",
                           p_time - clk);

                    printf("\nNo packets to transmit");
                }
            }
        }
    }

    return 0;
}
