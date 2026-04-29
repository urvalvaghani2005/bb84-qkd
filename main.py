import random
import hashlib
import matplotlib.pyplot as plt

def generate_bits(n):
    return [random.randint(0, 1) for _ in range(n)]

def generate_bases(n):
    return [random.choice(['+', 'x']) for _ in range(n)]

def measure(qubit, sender_basis, receiver_basis):
    return qubit if sender_basis == receiver_basis else random.randint(0, 1)

def eve_intercept(bits, bases):
    eve_bases = generate_bases(len(bits))
    return [measure(bits[i], bases[i], eve_bases[i]) for i in range(len(bits))]

def sift_keys(alice_bits, alice_bases, bob_bits, bob_bases):
    return ([alice_bits[i] for i in range(len(alice_bits)) if alice_bases[i] == bob_bases[i]],
            [bob_bits[i] for i in range(len(bob_bits)) if alice_bases[i] == bob_bases[i]])

def calculate_qber(alice, bob):
    return sum(a != b for a, b in zip(alice, bob)) / len(alice) if alice else 0

def privacy_amplification(key):
    return hashlib.sha256(''.join(map(str, key)).encode()).hexdigest()

def bb84_simulation(n=50, eve=False):
    alice_bits = generate_bits(n)
    alice_bases = generate_bases(n)
    bob_bases = generate_bases(n)

    transmitted_bits = eve_intercept(alice_bits, alice_bases) if eve else alice_bits
    bob_bits = [measure(transmitted_bits[i], alice_bases[i], bob_bases[i]) for i in range(n)]

    sifted_alice, sifted_bob = sift_keys(alice_bits, alice_bases, bob_bits, bob_bases)
    qber = calculate_qber(sifted_alice, sifted_bob)
    final_key = privacy_amplification(sifted_alice)

    print("QBER:", qber)
    print("Final Key:", final_key)

    return qber

bb84_simulation(50, eve=False)
bb84_simulation(50, eve=True)
