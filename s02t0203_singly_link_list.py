from s02t0108_node import Node


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Búsqueda (sin importar mayúsculas/minúsculas)
    def search(self, data):
        current = self.head
        while current:
            if current.data.lower() == data.lower():
                return current.data
            current = current.next
        return None

    # Inserción al final
    def append(self, data):
        new_node = Node(data)
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = new_node
        self.size += 1

    # Inserción en posición (1 = inicio)
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Índice {index} fuera de rango")

        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            self.size += 1
            return  # <-- faltaba este return

        # Recorrido hasta la posición
        current = self.head
        prev = None
        position = 1
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # Insertar al final
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Insertar en posición intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next


def main():
    my_list = SinglyLinkedList()

    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("Sugar")
    my_list.append("Eggs")

    my_list.print_list()

    print("\n--- Insertando dato intermedio ---")
    my_list.append_at_location("salt", 2)
    my_list.print_list()

    print("\n--- Probando búsqueda ---")
    for data in ["salt", "pepper", "sugar"]:
        found_value = my_list.search(data)
        if found_value:
            print(f"✅ Valor encontrado: {found_value}")
        else:
            print(f"❌ Valor no encontrado: {data}")


if __name__ == "__main__":
    main()