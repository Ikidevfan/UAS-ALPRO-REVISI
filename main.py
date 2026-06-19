import streamlit as st
from atm import ATM

atm = ATM()

st.title("🏧 SIMULASI MESIN ATM")

if "login" not in st.session_state:
    st.session_state.login = False


if not st.session_state.login:

    nomor_kartu = st.text_input(
        "Nomor Kartu"
    )

    pin = st.text_input(
        "PIN",
        type="password"
    )

    if st.button("Masuk"):

        if atm.login(nomor_kartu, pin):

            st.session_state.login = True
            st.session_state.nomor_kartu = nomor_kartu

            st.rerun()

        else:
            st.error("PIN salah atau kartu tidak ditemukan")

else:

    user = atm.ambil_data_user(
        st.session_state.nomor_kartu
    )

    st.success(
        f"Selamat datang {user['nama']}"
    )

    menu = st.sidebar.radio(
        "Menu",
        [
            "Cek Saldo",
            "Setor Tunai",
            "Tarik Tunai",
            "Transfer",
            "Riwayat Transaksi"
        ]
    )

    if menu == "Cek Saldo":

        st.header("Saldo")

        st.success(
            f"Rp {user['saldo']:,.0f}"
        )

    elif menu == "Setor Tunai":

        nominal = st.number_input(
            "Nominal",
            min_value=0
        )

        if st.button("Setor"):

            atm.setor_tunai(
                st.session_state.nomor_kartu,
                nominal
            )

            atm.simpan_transaksi(
                st.session_state.nomor_kartu,
                "SETOR",
                nominal,
                "Setor Tunai"
            )

            st.success("Berhasil")

    elif menu == "Tarik Tunai":

        nominal = st.number_input(
            "Nominal",
            min_value=0
        )

        if st.button("Tarik"):

            berhasil = atm.tarik_tunai(
                st.session_state.nomor_kartu,
                nominal
            )

            if berhasil:

                atm.simpan_transaksi(
                    st.session_state.nomor_kartu,
                    "TARIK",
                    nominal,
                    "Tarik Tunai"
                )
                st.success("Berhasil")
            else:
                st.error("Saldo tidak cukup")

    if st.button("Logout"):

        st.session_state.clear()

        st.rerun()

    elif menu == "Transfer":

        st.header("Transfer Antar Rekening")

        tujuan = st.text_input(
            "Nomor Rekening Tujuan"
        )

        nominal = st.number_input(
            "Nominal Transfer",
            min_value=0
        )

        if st.button("Transfer"):

            hasil = atm.transfer(
                st.session_state.nomor_kartu,
                tujuan,
                nominal
            )

            if hasil == "Transfer berhasil":

                atm.simpan_transaksi(
                    st.session_state.nomor_kartu,
                    "TRANSFER",
                    nominal,
                    f"Transfer ke {tujuan}"
                )

                st.success(hasil)

            else:
                st.error(hasil)

    elif menu == "Riwayat Transaksi":

        st.header("Riwayat Transaksi")

        df = atm.lihat_riwayat(
            st.session_state.nomor_kartu
        )

        if len(df) > 0:

            df = df[[
                "waktu",
                "jenis",
                "jumlah",
                "keterangan"
            ]]

            st.dataframe(
                df,
                use_container_width=True
            )

        else:
            st.info("Belum ada riwayat transaksi")

            st.header("Riwayat Transaksi")

            df = atm.lihat_riwayat(
                    st.session_state.nomor_kartu
                )
