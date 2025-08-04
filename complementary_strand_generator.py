def complementary_strand(rna):
   """
   Returns the complementary strand of the given RNA sequence.
  
   Args:
   rna (str): The RNA sequence consisting of 'A', 'U', 'C', and 'G'.
  
   Returns:
   str: The complementary RNA strand.

   
   """
   rna = rna.upper().replace('T', 'U')

   complement = {'A': 'U', 'U': 'A', 'C': 'G', 'G': 'C',
                'a': 'U', 'u': 'A', 'c': 'G', 'g': 'C'}
   return ''.join(complement[nucleotide] for nucleotide in rna)

def save_to_file(filename, data):
    """
    Saves the given string data to a text file.

    Args:
        filename (str): The name of the file to save.
        data (str): The string data to write to the file.
    """
    with open(filename, 'w') as file:
        file.write(data)

if __name__ == "__main__":
    
    normal_rna = ""

    splice_variant_rna = ""

    normal_rna_clean = normal_rna.replace('\n', '').replace(' ', '')
    splice_variant_rna_clean = splice_variant_rna.replace('\n', '').replace(' ', '')

    print("Normal: " + complementary_strand(normal_rna_clean))
    print("Variant: " + complementary_strand(splice_variant_rna_clean))

    save_to_file("normal_complementary_rna.txt", complementary_strand(normal_rna_clean))
    save_to_file("variant_complementary_rna.txt", complementary_strand(splice_variant_rna_clean))