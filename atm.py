import pandas as pd
from datetime import datetime

class ATM:

    def login(self, nomor_kartu, pin):

        df = pd.read_csv("data/akun.csv")

        user = df[
            (df["nomor_kartu"].astype(str) == nomor_kartu)
            &
            (df["pin"].astype(str) == pin)
        ]

        if len(user) > 0:
            return True

        return False

    def ambil_data_user(self, nomor_kartu):

        df = pd.read_csv("data/akun.csv")

        user = df[df["nomor_kartu"].astype(str) == nomor_kartu]

        return user.iloc[0]

    def setor_tunai(self, nomor_kartu, nominal):

        df = pd.read_csv("data/akun.csv")

        index = df[df["nomor_kartu"].astype(str) == nomor_kartu].index[0]

        df.loc[index, "saldo"] += nominal

        df.to_csv("data/akun.csv", index=False)

    def tarik_tunai(self, nomor_kartu, nominal):

        df = pd.read_csv("data/akun.csv")

        index = df[df["nomor_kartu"].astype(str) == nomor_kartu].index[0]

        saldo = df.loc[index, "saldo"]

        if nominal > saldo:
            return False

        df.loc[index, "saldo"] -= nominal

        df.to_csv("data/akun.csv", index=False)

        return True
    
    def transfer(self, pengirim, tujuan, nominal):

        df = pd.read_csv("data/akun.csv")

        if tujuan == pengirim:
            return "Tidak dapat transfer ke rekening sendiri"

        if tujuan not in df["nomor_kartu"].astype(str).values:
            return "Rekening tujuan tidak ditemukan"

        idx_pengirim = df[df["nomor_kartu"].astype(str) == pengirim].index[0]
        idx_tujuan = df[df["nomor_kartu"].astype(str) == tujuan].index[0]

        saldo_pengirim = df.loc[idx_pengirim, "saldo"]

        if nominal > saldo_pengirim:
            return "Saldo tidak cukup"

        df.loc[idx_pengirim, "saldo"] -= nominal
        df.loc[idx_tujuan, "saldo"] += nominal

        df.to_csv("data/akun.csv", index=False)

        return "Transfer berhasil"
    
    def simpan_transaksi(self, kartu, jenis, jumlah, keterangan):

        transaksi = pd.read_csv("data/transaksi.csv")

        waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        data_baru = pd.DataFrame(
            [[waktu, kartu, jenis, jumlah, keterangan]],
            columns=[
                "waktu",
                "nomor_kartu",
                "jenis",
                "jumlah",
                "keterangan"
            ]
        )

        transaksi = pd.concat(
            [transaksi, data_baru],
            ignore_index=True
        )

        transaksi.to_csv(
            "data/transaksi.csv",
            index=False
        )


    def lihat_riwayat(self, nomor_kartu):

        transaksi = pd.read_csv(
            "data/transaksi.csv"
        )

        transaksi = transaksi[
            transaksi["nomor_kartu"].astype(str)
            == nomor_kartu
        ]

        return transaksi