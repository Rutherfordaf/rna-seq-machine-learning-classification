"""Fetch every external input for the GSE68086 analysis.

Run once from the project root::

    python scripts/download_data.py          # skips files that already exist
    python scripts/download_data.py --force  # re-download everything

Downloads:
  * GEO count matrix and series matrix for GSE68086
  * Ensembl release-75 GTF, parsed to data/reference/ensembl75_GRCh37_gene_annotation.tsv
  * Enrichr gene-set libraries (GMT) used for enrichment
"""
from __future__ import annotations

import csv
import gzip
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
REF = ROOT / "data" / "reference"
GMT = REF / "genesets"

GEO = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE68nnn/GSE68086"
FILES = {
    RAW / "GSE68086_TEP_data_matrix.txt.gz": f"{GEO}/suppl/GSE68086_TEP_data_matrix.txt.gz",
    RAW / "GSE68086_series_matrix.txt.gz": f"{GEO}/matrix/GSE68086_series_matrix.txt.gz",
}
GTF_URL = "https://ftp.ensembl.org/pub/release-75/gtf/homo_sapiens/Homo_sapiens.GRCh37.75.gtf.gz"
LIBRARIES = ["MSigDB_Hallmark_2020", "KEGG_2021_Human", "GO_Biological_Process_2023", "Reactome_2022"]
ENRICHR = "https://maayanlab.cloud/Enrichr/geneSetLibrary?mode=text&libraryName={}"


def fetch(url: str, dest: Path, force: bool = False) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and not force:
        print(f"  exists  {dest.relative_to(ROOT)}")
        return
    print(f"  fetch   {url}")
    urllib.request.urlretrieve(url, dest)


def parse_gtf(gtf: Path, out: Path) -> None:
    rows = {}
    with gzip.open(gtf, "rt") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = line.rstrip("\n").split("\t")
            if f[2] != "gene":
                continue
            gid = re.search(r'gene_id "([^"]+)"', f[8]).group(1)
            name = re.search(r'gene_name "([^"]+)"', f[8])
            bt = re.search(r'gene_biotype "([^"]+)"', f[8])
            rows[gid] = (gid, name.group(1) if name else gid, bt.group(1) if bt else "NA",
                         f[0], f[3], f[4], f[6])
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["gene_id", "gene_name", "gene_biotype", "chrom", "start", "end", "strand"])
        w.writerows(rows.values())
    print(f"  parsed  {len(rows):,} genes -> {out.relative_to(ROOT)}")


def main(force: bool = False) -> None:
    print("GEO files")
    for dest, url in FILES.items():
        fetch(url, dest, force)

    print("Ensembl 75 annotation")
    annot = REF / "ensembl75_GRCh37_gene_annotation.tsv"
    if annot.exists() and not force:
        print(f"  exists  {annot.relative_to(ROOT)}")
    else:
        gtf = REF / "Homo_sapiens.GRCh37.75.gtf.gz"
        fetch(GTF_URL, gtf, force)
        parse_gtf(gtf, annot)
        gtf.unlink(missing_ok=True)

    print("Gene-set libraries")
    for lib in LIBRARIES:
        fetch(ENRICHR.format(lib), GMT / f"{lib}.gmt", force)
    print("done")


if __name__ == "__main__":
    main(force="--force" in sys.argv)
