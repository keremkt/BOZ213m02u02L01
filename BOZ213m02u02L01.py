digits = ['1111110',
          '0110000',
          '1101101',
          '1111001',
          '0110011',
          '1011011',
          '1011111',
          '1110000',
          '1111111',
          '1111011',
          ]


def led(on):
    return '#' if on else ' '


def print_number(num):
    lines = [[], [], [], [], []]
    for ch in str(num):
        a, b, c, d, e, f, g = [s == '1' for s in digits[int(ch)]]
        lines[0].append(led(a or f) + led(a) + led(a or b))
        lines[1].append(led(f) + ' ' + led(b))
        lines[2].append(led(e or f or g) + led(g) + led(b or c or g))
        lines[3].append(led(e) + ' ' + led(c))
        lines[4].append(led(d or e) + led(d) + led(c or d))
    for line in lines:
        print(' '.join(line))


print_number(int(input("Enter the number you wish to display: ")))
