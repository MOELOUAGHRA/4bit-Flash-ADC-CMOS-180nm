"""Integer microvolts keep all 15 comparator boundaries exact."""
LSB_UV = 112_500


def thermometer(uv):
    return tuple(int(uv >= k * LSB_UV) for k in range(1, 16))


def encode(c):
    """C0 first. Reject thermometer bubbles instead of silently repairing them."""
    if len(c) != 15 or any(bit not in (0,1) for bit in c):
        raise ValueError("Expected fifteen binary inputs")
    if any(b > a for a,b in zip(c,c[1:])):
        raise ValueError("Non-monotonic comparator pattern")
    s3 = c[7]
    s2 = (c[3] and not c[7]) or c[11]
    s1 = (c[1] and not c[3]) or (c[5] and not c[7]) or (c[9] and not c[11]) or c[13]
    s0 = any(c[k] and not c[k+1] for k in range(0,14,2)) or c[14]
    return 8*s3 + 4*s2 + 2*s1 + s0


if __name__ == "__main__":
    print("Lower bound (mV)   C0 ... C14         S3..S0")
    for n in range(16):
        uv = n * LSB_UV
        bits = thermometer(uv)
        print(f"{uv/1000:10.1f}         {''.join(map(str,bits))}    {encode(bits):04b}")
