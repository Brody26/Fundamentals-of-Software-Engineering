def decode_rle(text: str):
    """Разворачивает RLE-кодирование (цифра перед символом -> повтор символа)."""
    result = []
    repeat_count = 0

    for char in text:
        if char.isdigit():
            repeat_count = int(char)
            continue

        if repeat_count == 0:
            result.append(char)
        else:
            result.append(char * repeat_count)
            repeat_count = 0

    return ''.join(result)


def load_sequences(filename: str) -> dict:
    """Читает файл sequences в словарь с ключами '001', '002', ..."""
    with open(filename, 'r') as file:
        lines = [line for line in file.read().splitlines() if line.strip()]

    sequences = {}
    for j in range(len(lines)):
        parts = lines[j].split('\t')
        sequences['{:03}'.format(j + 1)] = {
            'protein': parts[0].strip(),
            'organism': parts[1].strip(),
            'sequence': decode_rle(parts[2].strip()),
        }
    return sequences


def find_sequence_by_protein(sequences: dict, protein_name: str):
    """Возвращает цепочку аминокислот по точному названию белка или None."""
    for record in sequences.values():
        if record['protein'] == protein_name:
            return record['sequence']
    return None


def search_sequence(sequences: dict, query: str):
    """Ищет подстроку во всех белках и возвращает список пар (organism, protein)."""
    decoded_query = decode_rle(query)
    matches = []

    for record in sequences.values():
        if decoded_query in record['sequence']:
            matches.append((record['organism'], record['protein']))

    return matches


def calc_diff(sequences: dict, protein_pair: list[str]):
    """Считает количество различающихся аминокислот между двумя белками."""
    found_sequences = []
    missing_proteins = []

    for protein_name in protein_pair:
        seq = find_sequence_by_protein(sequences, protein_name)
        if seq is None:
            missing_proteins.append(protein_name)
        else:
            found_sequences.append(seq)

    if missing_proteins:
        return f"MISSING: {', '.join(missing_proteins)}"

    seq1, seq2 = found_sequences[0], found_sequences[1]
    common_len = min(len(seq1), len(seq2))
    mismatches = sum(1 for a, b in zip(seq1[:common_len], seq2[:common_len]) if a != b)
    length_diff = abs(len(seq1) - len(seq2))

    return str(mismatches + length_diff)


def calc_mode(sequences: dict, protein_name: str):
    """Находит самую частую аминокислоту; при равенстве — первую по алфавиту."""
    seq = find_sequence_by_protein(sequences, protein_name)
    if seq is None:
        return f"MISSING: {protein_name}"

    counts = {}
    for char in seq:
        counts[char] = counts.get(char, 0) + 1

    best_char = ''
    max_count = 0
    for char, count in counts.items():
        if count > max_count or (count == max_count and char < best_char):
            max_count = count
            best_char = char

    return f"{best_char}          {max_count}"


def run_commands(
    sequences_file: str = 'sequences.0.txt',
    commands_file: str = 'commands.0.txt',
    output_file: str = 'genedata.0.txt',
    author_name: str = 'Nikita Grigench',
):
    sequences = load_sequences(sequences_file)

    with open(commands_file, 'r') as f:
        lines = [line for line in f.read().splitlines() if line.strip()]

    commands = {}
    for i in range(len(lines)):
        parts = lines[i].split('\t')
        commands['{:03}'.format(i + 1)] = {
            'op': parts[0].strip(),
            'args': [arg.strip() for arg in parts[1:]],
        }

    separator = '-' * 80
    output_lines = [
        author_name,
        'Genetic Searching',
        separator,
    ]

    for num, cmd in commands.items():
        op = cmd['op']
        args = cmd['args']

        if op == 'search':
            decoded_arg = decode_rle(args[0])
            output_lines.append(f"{num}   search   {decoded_arg} ")
            output_lines.append("organism\t\t\t\tprotein ")

            matches = search_sequence(sequences, args[0])
            if matches:
                for organism, protein in matches:
                    output_lines.append(f"{organism}\t\t{protein}")
            else:
                output_lines.append("NOT FOUND")

        elif op == 'diff':
            output_lines.append(f"{num}   diff   {args[0]}   {args[1]} ")
            output_lines.append("amino-acids difference: ")
            output_lines.append(calc_diff(sequences, args))

        elif op == 'mode':
            output_lines.append(f"{num}   mode   {args[0]}  ")
            output_lines.append("amino-acid occurs: ")
            output_lines.append(calc_mode(sequences, args[0]))

        output_lines.append(separator)

    with open(output_file, 'w') as out_file:
        out_file.write('\n'.join(output_lines) + '\n')

run_commands()