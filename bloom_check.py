#!/usr/bin/env python3
"""bloom_check - Probabilistic set membership with Bloom filter."""
import sys,math,hashlib
class Bloom:
    def __init__(s,n=1000,fp=0.01):
        s.m=int(-n*math.log(fp)/(math.log(2)**2));s.k=int(s.m/n*math.log(2));s.bits=bytearray(s.m//8+1)
    def _hashes(s,item):
        for i in range(s.k):
            h=int(hashlib.sha256(f"{item}:{i}".encode()).hexdigest(),16)%s.m;yield h
    def add(s,item):
        for h in s._hashes(item):s.bits[h//8]|=1<<(h%8)
    def check(s,item):return all(s.bits[h//8]&(1<<(h%8)) for h in s._hashes(item))
    def fp_rate(s):ones=sum(bin(b).count('1') for b in s.bits);return(ones/s.m)**s.k
if __name__=="__main__":
    if len(sys.argv)<2:print("Usage: bloom_check.py <test|interactive>");sys.exit(1)
    if sys.argv[1]=="test":
        b=Bloom(10000,0.01);words=["hello","world","foo","bar","baz"]
        for w in words:b.add(w)
        for w in words+["missing","nope"]:print(f"{w}: {'maybe' if b.check(w) else 'NO'}")
        print(f"FP rate: {b.fp_rate():.4%}")
    else:
        n=int(input("Expected items: "));b=Bloom(n)
        while True:
            cmd=input("> ").split();
            if cmd[0]=="add":b.add(cmd[1]);print("added")
            elif cmd[0]=="check":print("maybe" if b.check(cmd[1]) else "NO")
            elif cmd[0]=="quit":break
