"""Otonom arac hiz ve engel mesafesi degerlendirme fonksiyonlari."""


def hiz_degerlendir(hiz: float) -> str:
    """Arac hizina (km/s) gore hiz seviyesini dondurur."""
    if hiz <= 0.0:
        return 'duruyor'
    if hiz <= 30.0:
        return 'dusuk'
    if hiz <= 70.0:
        return 'normal'
    return 'yuksek'


def engel_degerlendir(mesafe: float) -> str:
    """Engele olan mesafeye (metre) gore risk seviyesini dondurur."""
    if mesafe < 5.0:
        return 'kritik'
    if mesafe < 15.0:
        return 'dikkat'
    return 'guvenli'


def karar_ver(hiz: float, mesafe: float) -> str:
    """Hiz ve engel seviyelerini birlestirip surus karari uretir."""
    hiz_seviyesi = hiz_degerlendir(hiz)
    engel_seviyesi = engel_degerlendir(mesafe)

    if engel_seviyesi == 'kritik':
        return 'fren'
    if engel_seviyesi == 'dikkat' and hiz_seviyesi in ('normal', 'yuksek'):
        return 'yavasla'
    return 'devam'
