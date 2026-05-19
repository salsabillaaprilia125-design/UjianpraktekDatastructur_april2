class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_di_awal(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_di_akhir(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def traversal(self):
        if not self.head:
            print("Linked List Kosong")
            return
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

    def searching_data(self, key):
        print(f"Cari data {key}:")
        current = self.head
        while current:
            if current.data == key:
                print("Data ditemukan\n")
                return True
            current = current.next
        print("Data tidak ditemukan\n")
        return False

    def delete_node(self, key):
        print(f"Hapus data {key}:")
        current = self.head
        
        if current and current.data == key:
            self.head = current.next
            return

        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        if not current:
            print("Data tidak ditemukan untuk dihapus.\n")
            return

        prev.next = current.next

llist = LinkedList()

print("Insert: 10, 20, 30, 40")
llist.insert_di_akhir(10)
llist.insert_di_akhir(20)
llist.insert_di_akhir(30)
llist.insert_di_akhir(40)

print("Hasil Linked List:")
llist.traversal()
print()

llist.searching_data(30)

llist.delete_node(20)
llist.traversal()