from pathlib import Path
import requests
from Bio import SeqIO
from Bio.SeqRecord import SeqRecord


PROTEIN_ACCESSIONS = {
    "Human": "P42858",
    "Mouse": "P42859",
    "Rat": "P51111",
    "Takifugu": "P51112"
}


def retrieve_protein_sequence(accession):
    url = (
        "https://rest.uniprot.org/uniprotkb/"
        f"{accession}.fasta"
    )

    response = requests.get(
        url,
        timeout=30
    )

    response.raise_for_status()

    from io import StringIO

    records = list(
        SeqIO.parse(
            StringIO(response.text),
            "fasta"
        )
    )

    if len(records) != 1:
        raise ValueError(
            f"Expected one FASTA record for {accession}; "
            f"found {len(records)}."
        )

    return records[0]


def retrieve_all_sequences():
    records = []

    for species, accession in PROTEIN_ACCESSIONS.items():
        record = retrieve_protein_sequence(accession)

        record.id = f"{species}|{accession}"
        record.name = record.id
        record.description = species

        records.append(record)

    return records


def save_sequences(records, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    SeqIO.write(
        records,
        str(output_path),
        "fasta"
    )

    return output_path
