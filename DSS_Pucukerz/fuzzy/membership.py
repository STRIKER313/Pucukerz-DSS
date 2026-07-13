def trapesium(x, a, b, c, d):
    if x <= a or x >= d:
        return 0.0

    if b <= x <= c:
        return 1.0

    if a < x < b:
        if b == a:
            return 1.0
        return (x - a) / (b - a)

    if c < x < d:
        if d == c:
            return 1.0
        return (d - x) / (d - c)

    return 0.0


def segitiga(x, a, b, c):
    if x <= a or x >= c:
        return 0.0

    if x == b:
        return 1.0

    if a < x < b:
        return (x - a) / (b - a)

    if b < x < c:
        return (c - x) / (c - b)

    return 0.0


def fuzzifikasi_umur(x):
    return {
        "Muda": trapesium(x, 0, 0, 25, 35),
        "Mapan": segitiga(x, 30, 42.5, 55),
        "Pensiun": trapesium(x, 50, 65, 100, 100)
    }


def fuzzifikasi_per(x):
    return {
        "Murah": trapesium(x, 0, 0, 10, 15),
        "Wajar": segitiga(x, 12, 18.5, 25),
        "Mahal": trapesium(x, 20, 30, 100, 100)
    }


def fuzzifikasi_roe(x):
    return {
        "Rendah": trapesium(x, 0, 0, 7, 12),
        "Sedang": segitiga(x, 10, 15, 20),
        "Tinggi": trapesium(x, 18, 25, 100, 100)
    }


def fuzzifikasi_der(x):
    return {
        "Aman": trapesium(x, 0, 0, 0.8, 1.2),
        "Wajar": segitiga(x, 1.0, 1.5, 2.0),
        "Bahaya": trapesium(x, 1.8, 2.5, 10, 10)
    }


def fuzzifikasi(umur, per, roe, der):
    return {
        "umur": fuzzifikasi_umur(umur),
        "per": fuzzifikasi_per(per),
        "roe": fuzzifikasi_roe(roe),
        "der": fuzzifikasi_der(der)
    }