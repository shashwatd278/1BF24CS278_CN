import random
import time

NO_OF_PACKETS = 10


def arrand(a: int) -> int:
    rn = (random.randint(0, 32767) % 10) % a
    return 1 if rn == 0 else rn


def main() -> None:
    packet_size = [arrand(6) * 10 for _ in range(NO_OF_PACKETS)]
    p_sz_rm = 0

    for i in range(NO_OF_PACKETS):
        print(f"\nPacket[{i}]: {packet_size[i]} bytes")

    o_rate = int(input("\nEnter the output rate: "))
    b_size = int(input("Enter the bucket size: "))

    for i in range(NO_OF_PACKETS):
        if (packet_size[i] + p_sz_rm) > b_size:
            if packet_size[i] > b_size:
                print("\nIncoming packet size is greater than bucket capacity - Packet rejected")
            else:
                print("\nBucket capacity exceeded - Packet rejected")
        else:
            p_sz_rm += packet_size[i]
            print(f"\nIncoming packet size: {packet_size[i]}")
            print(f"\nBytes remaining to transmit: {p_sz_rm}")

            p_time = arrand(4) * 10
            print(f"\nTime left for transmission: {p_time} units")

            for clk in range(10, p_time + 1, 10):
                time.sleep(1)

                if p_sz_rm > 0:
                    if p_sz_rm <= o_rate:
                        op = p_sz_rm
                        p_sz_rm = 0
                    else:
                        op = o_rate
                        p_sz_rm -= o_rate

                    print(f"\nPackets of size {op} transmitted")
                    print(f"\nBytes remaining to transmit: {p_sz_rm}")
                else:
                    print(f"\nTime left for transmission: {p_time - clk} units")
                    print("\nNo packets to transmit")


if __name__ == "__main__":
    main()
