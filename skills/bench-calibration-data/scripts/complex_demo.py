"""Explicit SYNTHETIC example in milliohms, not an instrument calibration."""
import cmath,math
def demo():
    raw=complex(9,-5);g=cmath.rect(.97,math.radians(9));v=g*raw
    assert abs(v)<abs(raw) and v.real>raw.real
    return (raw,g,v)
if __name__=="__main__":
    r,g,z=demo();print("SYNTHETIC  Zraw[mOhm] =",r," G[1] =",g," Zcorrected[mOhm] =",z)
