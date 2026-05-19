class Node:
    def __init__(self, judul, penyanyi):
        self.judul = judul
        self.penyanyi = penyanyi
        self.next = None
        self.prev = None

class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None
        self.current_playing = None

    def tambah_lagu(self, judul, penyanyi):
        new_node = Node(judul, penyanyi)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            new_node.prev = self.head
            self.current_playing = new_node
        else:
            tail = self.head.prev
            tail.next = new_node
            new_node.prev = tail
            new_node.next = self.head
            self.head.prev = new_node
        print(f"Lagu '{judul} - {penyanyi}' berhasil ditambahkan.")

    def hapus_lagu(self, judul):
        if not self.head:
            print("Playlist kosong.")
            return

        curr = self.head
        found = False
        
        while True:
            if curr.judul.lower() == judul.lower():
                found = True
                break
            curr = curr.next
            if curr == self.head:
                break

        if not found:
            print(f"Lagu dengan judul '{judul}' tidak ditemukan.")
            return

        print(f"Lagu '{curr.judul} - {curr.penyanyi}' berhasil dihapus.")
        
        if curr.next == self.head and curr.prev == self.head:
            self.head = None
            self.current_playing = None
            return

        if self.current_playing == curr:
            self.current_playing = curr.next

        if curr == self.head:
            self.head = curr.next

        curr.prev.next = curr.next
        curr.next.prev = curr.prev

    def tampilkan_playlist(self):
        if not self.head:
            print("Playlist Kosong.")
            return
        print("\nPlaylist:")
        curr = self.head
        idx = 1
        while True:
            print(f"{idx}. {curr.judul} - {curr.penyanyi}")
            curr = curr.next
            idx += 1
            if curr == self.head:
                break

    def next_lagu(self):
        if self.current_playing:
            self.current_playing = self.current_playing.next
            self.tampilkan_status_putar()
        else:
            print("Tidak ada lagu di playlist.")

    def prev_lagu(self):
        if self.current_playing:
            self.current_playing = self.current_playing.prev
            self.tampilkan_status_putar()
        else:
            print("Tidak ada lagu di playlist.")

    def cari_lagu(self, judul):
        if not self.head:
            print("Playlist kosong.")
            return
        curr = self.head
        while True:
            if curr.judul.lower() == judul.lower():
                print(f"Lagu Ditemukan: {curr.judul} - {curr.penyanyi}")
                return
            curr = curr.next
            if curr == self.head:
                break
        print(f"Lagu dengan judul '{judul}' tidak ditemukan.")

    def tampilkan_status_putar(self):
        if self.current_playing:
            print(f"\nNow Playing:\n{self.current_playing.judul} - {self.current_playing.penyanyi}")
            print(f"\nNext Lagu:\n{self.current_playing.next.judul} - {self.current_playing.next.penyanyi}")
        else:
            print("\nNow Playing: Belum ada lagu.")

def main():
    playlist = CircularDoublyLinkedList()
    
    playlist.tambah_lagu("Hati-Hati di Jalan", "Tulus")
    playlist.tambah_lagu("Monokrom", "Tulus")
    playlist.tambah_lagu("Sial", "Mahalini")
    
    playlist.tampilkan_playlist()
    playlist.tampilkan_status_putar()
    
    while True:
        print("\n===== MENU PLAYLIST =====")
        print("1. Tambah Lagu")
        print("2. Hapus Lagu")
        print("3. Tampilkan Playlist")
        print("4. Next Lagu")
        print("5. Prev Lagu")
        print("6. Cari Lagu")
        print("7. Keluar")
        
        pilihan = input("Pilih menu (1-7): ")
        
        if pilihan == "1":
            judul = input("Masukkan Judul Lagu: ")
            penyanyi = input("Masukkan Nama Penyanyi: ")
            playlist.tambah_lagu(judul, penyanyi)
        elif pilihan == "2":
            judul = input("Masukkan Judul Lagu yang ingin dihapus: ")
            playlist.hapus_lagu(judul)
        elif pilihan == "3":
            playlist.tampilkan_playlist()
            playlist.tampilkan_status_putar()
        elif pilihan == "4":
            playlist.next_lagu()
        elif pilihan == "5":
            playlist.prev_lagu()
        elif pilihan == "6":
            judul = input("Masukkan Judul Lagu yang dicari: ")
            playlist.cari_lagu(judul)
        elif pilihan == "7":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid, mohon masukkan angka 1-7.")

if __name__ == "__main__":
    main()