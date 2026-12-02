def hitung_nilai_akhir(tugas, uts, uas):
    if not (0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100):
        return "Error: Nilai tidak valid"

    nilai_akhir = (3 * tugas + 3 * uts + 4 * uas) / 10

    if nilai_akhir >= 60:
        return "Lulus"
    else:
        return "Tidak Lulus"
