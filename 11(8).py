def input_integer(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Data yang anda input salah, silakan dicoba lagi")


def hitung_rata_tugas(banyak_tugas):
    if banyak_tugas <= 0:
        return 0.0
    total = 0
    for i in range(1, banyak_tugas + 1):
        nilai_tugas = input_integer(f"Masukan Nilai Tugas ke-{i} : ")
        total += nilai_tugas
    return total / banyak_tugas


def hitung_nilai_akhir(uts, uas, rata_tugas):
    nilai_akhir = (0.30 * uts) + (0.40 * uas) + (0.30 * rata_tugas)
    return round(nilai_akhir, 1)


def tentukan_indeks_predikat(nilai_akhir):
    if 85 <= nilai_akhir <= 100:
        return "A", "BAIK SEKALI"
    elif 75 <= nilai_akhir <= 84:
        return "B", "BAIK"
    elif 60 <= nilai_akhir <= 74:
        return "C", "CUKUP"
    elif 0 <= nilai_akhir <= 59:
        return "D", "KURANG"
    else:
        return "-", "NILAI DILUAR JANGKAUAN"


def cetak_header():
    print("*" * 35)
    print("PROGRAM HITUNG NILAI MAHASISWA")
    print("*" * 35)
    print()
    print("*" * 35)


def cetak_hasil(rata_tugas, nilai_akhir, indeks, predikat):
    print(f"Rata-Rata Nilai Tugas : {rata_tugas}")
    print(f"Nilai Akhir           : {nilai_akhir}")
    print(f"Nilai indeks          : {indeks}")
    print(f"Nilai Predikat        : {predikat}")


def main():
    ulang = "y"
    while ulang.lower() == "y":
        cetak_header()

        uts = input_integer("Masukan Nilai UTS : ")
        uas = input_integer("Masukan Nilai UAS : ")
        quiz = input_integer("Masukan Nilai QUIZ : ")
        banyak_tugas = input_integer("Masukan Banyak Tugas : ")

        rata_tugas = hitung_rata_tugas(banyak_tugas)
        nilai_akhir = hitung_nilai_akhir(uts, uas, rata_tugas)
        indeks, predikat = tentukan_indeks_predikat(nilai_akhir)

        cetak_hasil(rata_tugas, nilai_akhir, indeks, predikat)

        ulang = input("COBA LAGI(y/t) ? ")
        print()


if __name__ == "__main__":
    main()