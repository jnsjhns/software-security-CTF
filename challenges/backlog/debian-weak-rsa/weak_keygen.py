from Crypto.PublicKey import RSA
import random

def make_randfunc(seed):
    """Simulate the broken random generator: everything depends on a single integer (the PID)."""
    rng = random.Random(seed)
    def randfunc(n):
        return bytes(rng.getrandbits(8) for _ in range(n))
    return randfunc

def generate_key_from_pid(pid, bits=1024):
    randfunc = make_randfunc(pid)
    return RSA.generate(bits, randfunc=randfunc)