from pathlib import Path
import math
from collections import Counter

import pandas as pd
from Bio import AlignIO


def calculate_conservation(alignment_file, human_id="P42858"):
    alignment_file = Path(alignment_file)

    if not alignment_file.exists():
        raise FileNotFoundError(
            f"Alignment file not found: {alignment_file}"
        )

    alignment = AlignIO.read(
        str(alignment_file),
        "fasta"
    )

    human_records = [
        record for record in alignment
        if human_id in record.id
    ]

    if len(human_records) != 1:
        raise ValueError(
            f"Expected exactly one human sequence containing "
            f"{human_id}; found {len(human_records)}."
        )

    human_sequence = str(human_records[0].seq)
    results = []
    human_position = 0

    for column_index in range(alignment.get_alignment_length()):
        residues = [
            str(record.seq[column_index]).upper()
            for record in alignment
        ]

        if human_sequence[column_index] in {"-", "."}:
            continue

        human_position += 1

        valid_residues = [
            residue for residue in residues
            if residue not in {"-", ".", "X", "?"}
        ]

        counts = Counter(valid_residues)
        total = len(valid_residues)

        if total == 0:
            entropy = float("nan")
            conservation = float("nan")
        else:
            entropy = -sum(
                (count / total) * math.log2(count / total)
                for count in counts.values()
            )

            if total > 1:
                conservation = 1 - (
                    entropy / math.log2(total)
                )
            else:
                conservation = 1.0

        results.append({
            "Human_Position": human_position,
            "Human_AA": human_sequence[column_index],
            "Number_of_Sequences": total,
            "Shannon_Entropy": entropy,
            "Conservation_Score": conservation
        })

    return pd.DataFrame(results)


def save_conservation_data(df, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(output_path, index=False)

    return output_path
