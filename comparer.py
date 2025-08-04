# Paste your sequences here
sequences = [
    "abracadabra",
    "adsrcadabra"
]

# Strip whitespace and ensure lowercase
sequences = [seq.replace("\n", "").replace("\u200b", "").lower() for seq in sequences]

#Determine if all sequences are the same
all_same = all(seq == sequences[0] for seq in sequences)
print(f"All sequences identical? {all_same}\n")

#Identify the shortest sequence
shortest_seq = min(sequences, key=len)
print(f"Shortest sequence length: {len(shortest_seq)}")

#Compare shortest sequence to all sequences
for idx, seq in enumerate(sequences):
    print(f"\nSequence {idx+1} (len {len(seq)}):")
    if shortest_seq in seq:
        print("→ Exact match found")
    else:
        print("→ No exact match")

#Generates mismatch
alignment = []
for i in range(min(len(seq), len(shortest_seq))):
    if seq[i] == shortest_seq[i]:
        alignment.append(seq[i])
    else:
        alignment.append("→")
print("".join(alignment))

