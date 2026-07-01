# Bioinformatics FASTA Statistics Tool

## Description

This bioinformatics tool calculates:

- Sequence Length
- GC Content

## Project Structure

```
bioinfo_tool/
│
├── fasta_stats.py
├── sample.fasta
├── requirements.txt
├── Dockerfile
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python fasta_stats.py
```

## Expected Output

```text
Sequence ID: seq1
Sequence Length: 32
GC Content: 56.25%
```

## Docker Build

```bash
docker build -t fasta-tool .
```

## Docker Run

```bash
docker run fasta-tool
```

## Author

Tejas