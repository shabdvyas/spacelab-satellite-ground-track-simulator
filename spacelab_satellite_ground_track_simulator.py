import math
def track(alt=550,incl=53,orbits=3,steps=8):
    period=2*math.pi*math.sqrt((6371+alt)**3/398600.44)/60
    print(f"Altitude {alt} km inclination {incl} deg period {period:.1f} min")
    for orb in range(orbits):
        print(f"Orbit {orb+1}:")
        for s in range(steps):
            frac=s/steps; t_min=(orb+frac)*period
            lat=incl*math.sin(2*math.pi*frac)
            lon=(frac*360 - 360*t_min/1436 - orb*360*period/1436) % 360
            if lon>180: lon-=360
            print(f"  t+{t_min:6.1f} min lat {lat:+6.1f} lon {lon:+7.1f}")
def main(): track()
if __name__=="__main__": main()
