from scipy.spatial.distance import cityblock

def distanta_manuala(x,y):
    """Calculeaza prin formula de baza"""
    return sum(abs(a-b) for a,b, in zip(x,y))

def distanta_scipy(x,y):
    """Calculeaza prin scipy"""
    return cityblock(x,y)