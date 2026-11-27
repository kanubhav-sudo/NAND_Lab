
import sys
from pathlib import Path

# Predefined Hack symbols
SYMBOLS = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "SCREEN": 16384,
    "KBD": 24576
}

for i in range(16):
    SYMBOLS[f"R{i}"] = i

# Destination codes
DEST = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111"
}

# Computation codes
COMP = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "M": "1110000",
    "!D": "0001101",
    "!A": "0110001",
    "!M": "1110001",
    "-D": "0001111",
    "-A": "0110011",
    "-M": "1110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "M+1": "1110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "M-1": "1110010",
    "D+A": "0000010",
    "D+M": "1000010",
    "D-A": "0010011",
    "D-M": "1010011",
    "A-D": "0000111",
    "M-D": "1000111",
    "D&A": "0000000",
    "D&M": "1000000",
    "D|A": "0010101",
    "D|M": "1010101"
}

# Jump codes
JUMP = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}


def clean_lines(source):
    lines = []

    for line_number, line in enumerate(source.splitlines(), 1):
        line = line.split("//")[0].strip()

        if line:
            lines.append((line, line_number))

    return lines


def first_pass(lines):
    symbols = SYMBOLS.copy()
    instructions = []
    rom_address = 0

    for line, line_number in lines:

        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if label in symbols:
                print(
                    f"Warning: Line {line_number}: "
                    f"Duplicate label '{label}'"
                )
            else:
                symbols[label] = rom_address

        else:
            instructions.append((line, line_number))
            rom_address += 1

    return symbols, instructions


def second_pass(symbols, instructions):
    machine_code = []
    next_variable = 16

    for line, line_number in instructions:

        try:
            if line.startswith("@"):

                value = line[1:]

                if value.isdigit():
                    address = int(value)

                else:
                    if value not in symbols:
                        symbols[value] = next_variable
                        next_variable += 1

                    address = symbols[value]

                if not 0 <= address <= 32767:
                    raise ValueError("Address out of range")

                binary = format(address, "016b")

            else:
                dest = ""
                jump = ""

                if ";" in line:
                    line, jump = line.split(";", 1)

                if "=" in line:
                    dest, comp = line.split("=", 1)

             # Normalize destination order
                    if len(set(dest)) != len(dest):
                        raise ValueError(f"Invalid destination: {dest}")

                    dest = "".join(
                        register for register in "AMD"
                        if register in dest
                )

                else:
                    comp = line

                if comp not in COMP:
                    raise ValueError(f"Invalid computation: {comp}")

                if dest not in DEST:
                    raise ValueError(f"Invalid destination: {dest}")

                if jump not in JUMP:
                    raise ValueError(f"Invalid jump: {jump}")

                binary = (
                    "111"
                    + COMP[comp]
                    + DEST[dest]
                    + JUMP[jump]
                )

            machine_code.append(binary)

        except ValueError as error:
            raise ValueError(
                f"Line {line_number}: {error}"
            ) from error

    return machine_code


def assemble(input_file):
    input_path = Path(input_file)

    source = input_path.read_text(encoding="utf-8")

    lines = clean_lines(source)

    symbols, instructions = first_pass(lines)

    machine_code = second_pass(symbols, instructions)

    output_path = input_path.with_suffix(".hack")

    output_path.write_text(
        "\n".join(machine_code) + "\n",
        encoding="utf-8"
    )

    print("Assembly successful!")
    print(f"Output file: {output_path}")
    print(f"Instructions: {len(machine_code)}")


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python3 assembler.py filename.asm")
        sys.exit(1)

    try:
        assemble(sys.argv[1])

    except (OSError, ValueError) as error:
        print("Assembler Error:", error)
        sys.exit(1)
