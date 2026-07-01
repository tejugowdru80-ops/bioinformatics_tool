from Bio import SeqIO

file = "sample.fasta"

for record in SeqIO.parse(file, "fasta"):
    seq = str(record.seq)

    gc = ((seq.count("G") + seq.count("C")) / len(seq)) * 100

    print("Sequence ID:", record.id)
    print("Sequence Length:", len(seq))
    print("GC Content: {:.2f}%".format(gc))