from pathlib import Path
import shutil
import subprocess

from Bio import AlignIO


def run_mafft(
    input_fasta,
    output_fasta,
    mafft_executable="mafft"
):
    input_fasta = Path(input_fasta)
    output_fasta = Path(output_fasta)

    if not input_fasta.exists():
        raise FileNotFoundError(
            f"Input FASTA not found: {input_fasta}"
        )

    if shutil.which(mafft_executable) is None:
        raise RuntimeError(
            "MAFFT was not found. Install MAFFT and ensure "
            "its executable is available in PATH."
        )

    output_fasta.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    command = [
        mafft_executable,
        "--auto",
        str(input_fasta)
    ]

    with output_fasta.open("w") as output_file:
        subprocess.run(
            command,
            stdout=output_file,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )

    return output_fasta


def validate_alignment(alignment_file):
    alignment_file = Path(alignment_file)

    if not alignment_file.exists():
        raise FileNotFoundError(
            f"Alignment file not found: {alignment_file}"
        )

    alignment = AlignIO.read(
        str(alignment_file),
        "fasta"
    )

    if len(alignment) < 2:
        raise ValueError(
            "At least two sequences are required "
            "for comparative conservation analysis."
        )

    lengths = {
        len(record.seq)
        for record in alignment
    }

    if len(lengths) != 1:
        raise ValueError(
            "Alignment sequences do not have equal lengths."
        )

    return {
        "number_of_sequences": len(alignment),
        "alignment_length": alignment.get_alignment_length()
    }
