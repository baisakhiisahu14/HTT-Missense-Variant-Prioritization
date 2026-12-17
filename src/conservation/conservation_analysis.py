
import numpy as np
import pandas as pd

from Bio import AlignIO
from collections import Counter


def calculate_conservation(alignment_file):
    """
    Calculate residue-level evolutionary conservation
    using normalized Shannon entropy.

    The alignment must contain a human huntingtin sequence.
    """

    alignment = AlignIO.read(alignment_file, "fasta")

    human_record = next(
        record for record in alignment
        if "P42858" in record.id
        or "human" in record.id.lower()
    )

    human_sequence = str(human_record.seq)

    results = []
    human_position = 0

    for column_index in range(
        alignment.get_alignment_length()
    ):

        residues = [
            record.seq[column_index]
            for record in alignment
            if record.seq[column_index] not in ["-", "X", "?"]
        ]

        human_residue = human_sequence[column_index]

        if human_residue == "-":
            continue

        human_position += 1

        if len(residues) < 2:
            conservation_score = np.nan

        else:
            counts = Counter(residues)
            frequencies = np.array(
                list(counts.values()), dtype=float
            ) / len(residues)

            entropy = -np.sum(
                frequencies * np.log2(frequencies)
            )

            max_entropy = np.log2(len(residues))

            if max_entropy == 0:
                conservation_score = 1.0
            else:
                conservation_score = (
                    1 - entropy / max_entropy
                )

        results.append({
            "Human_Position": human_position,
            "Human_Amino_Acid": human_residue,
            "Conservation_Score": conservation_score,
            "Number_of_Sequences": len(residues)
        })

    return pd.DataFrame(results)
