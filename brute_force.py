"""
- Caesar cipher brute force & frequency analysis.
- Using Caesar cipher frequency analysis from Cornell frequency averages.
https://pi.math.cornell.edu/~mec/2003-2004/cryptography/subs/frequencies.html

Tries all 26 Caesar shifts on a given ciphertext and ranks results by the
English letter frequency to surface most likely plaintext.
"""

ENGLISH_FREQ = {
    'a': 0.0812, 'b': 0.0149, 'c': 0.0271, 'd': 0.0432,
    'e': 0.1202, 'f': 0.0230, 'g': 0.0203, 'h': 0.0592,
    'i': 0.0731, 'j': 0.0010, 'k': 0.0069, 'l': 0.0398,
    'm': 0.0261, 'n': 0.0695, 'o': 0.0768, 'p': 0.0182,
    'q': 0.0011, 'r': 0.0602, 's': 0.0628, 't': 0.0910,
    'u': 0.0288, 'v': 0.0111, 'w': 0.0209, 'x': 0.0017,
    'y': 0.0211, 'z': 0.0007,
}

# Decrypt a Caesar Cipher with a given shift.
def caesar_decrypt(ciphertext: str, shift: int) -> str:
    result = []
    for ch in ciphertext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base - shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

# Score string by how closely its letter frequencies match english
def frequency_score(text: str) -> float:
    # Uses chi-squared distance - lower is better. Higher score = more english like
    letters = [ch.lower() for ch in text if ch.isalpha()]
    if not letters:
        return 0.0

    counts = {ch: 0 for ch in 'abcdefghijklmnopqrstuvwxyz'}
    for ch in letters:
        counts[ch] += 1

    total = len(letters)
    chi_sq = 0.0
    for ch in counts:
        observed = counts[ch] / total
        expected = ENGLISH_FREQ[ch]
        chi_sq += ((observed - expected) ** 2) / expected

    return  -chi_sq # Negate higher = better

# Try 26 shifts and return results sorted by frequency score.
def brute_force(ciphertext: str, top_n: int = 5) -> list [dict]:
    candidates = []
    for shift in range(26):
        plaintext = caesar_decrypt(ciphertext, shift)
        score = frequency_score(plaintext)
        candidates.append({
            'shift': shift,
            'plaintext': plaintext,
            'score': score
        })

    candidates.sort(key=lambda x: x['score'], reverse=True)
    return candidates[:top_n]

# Pretty-print results
def display_results(results: list[dict]) -> None:
    print(f"\n{'Rank':<5} {'Shift':<7} {'Score':<10} Plaintext")
    print("-" * 60)
    for i, result in enumerate(results, 1):
        preview = result['plaintext'][:50]
        if len(result['plaintext']) > 50:
            preview += "..."
        print(f"{i:<5} {result['shift']:<7} {result['score']:<10.4f} {preview}")

def main() -> None:
    print("Caesar Cipher Brute Force")
    print("=" * 60)

    ciphertext = input("Enter ciphertext: ").strip()
    if not ciphertext:
        print("No input provided.")
        return

    print("\nAll 26 shifts (sorted by English frequency likelihood):")
    results = brute_force(ciphertext, top_n=26)
    display_results(results)

    print(f"\nMost likely plaintext (shift {results[0]['shift']}):")
    print(f"  {results[0]['plaintext']}")


if __name__ == "__main__":
    main()