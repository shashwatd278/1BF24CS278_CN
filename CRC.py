def xor(check_value: list[str], gen_poly: str, n: int) -> None:
    for j in range(1, n):
        check_value[j] = '0' if check_value[j] == gen_poly[j] else '1'


def crc(data: str, gen_poly: str, data_length: int, n: int) -> str:
    padded_buffer = list(data) + ['']
    check_value = padded_buffer[:n]
    i = n

    while i <= data_length + n - 1:
        if check_value[0] == '1':
            xor(check_value, gen_poly, n)

        for j in range(n - 1):
            check_value[j] = check_value[j + 1]
        check_value[n - 1] = padded_buffer[i]
        i += 1

    return "".join(check_value[: n - 1])


def receiver(gen_poly: str, data_length: int, n: int) -> None:
    received_data = input("\nEnter the data received: ").strip()
    print(f"Data received: {received_data}")

    remainder = crc(received_data, gen_poly, data_length, n)

    if '1' in remainder:
        print("Error detected")
    else:
        print("No error detected")


def main() -> None:
    data = input("Enter data to be transmitted: ").strip()
    gen_poly = input("Enter the generating polynomial: ").strip()

    data_length = len(data)
    n = len(gen_poly)

    padded_data = data + ('0' * (n - 1))
    print(f"\nData padded with N-1 zeros: {padded_data}")

    check_value = crc(padded_data, gen_poly, data_length, n)
    print(f"CRC or check value is: {check_value}")

    final_data = data + check_value
    print(f"Final data to be sent: {final_data}")

    receiver(gen_poly, data_length, n)


if __name__ == "__main__":
    main()
