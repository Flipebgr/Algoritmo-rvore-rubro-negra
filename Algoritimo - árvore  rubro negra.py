class Node:
    def __init__(self, key, color="R"):
        self.key = key
        self.color = color
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    def __init__(self):
        self.NIL = Node(None, "B")
        self.root = self.NIL
        self.log = []

    #  IMPRESSÃO 
    def print_tree(self):
        if self.root == self.NIL:
            print("(árvore vazia)")
            return

        from collections import deque
        levels = []
        queue = deque([(self.root, 0)])

        while queue:
            node, level = queue.popleft()
            if len(levels) <= level:
                levels.append([])
            levels[level].append(node)

            if node != self.NIL:
                queue.append((node.left, level + 1))
                queue.append((node.right, level + 1))

        height = len(levels)
        max_width = 2 ** height

        for i, level in enumerate(levels):
            indent = max_width // (2 ** (i + 1))
            between = max_width // (2 ** i)

            # nós
            line = " " * indent
            for node in level:
                if node == self.NIL:
                    line += "     " + " " * between
                else:
                    line += f"{node.key}({node.color})".center(5) + " " * between
            print(line)

            # ligações
            if i < height - 1:
                link = " " * indent
                for node in level:
                    if node != self.NIL:
                        left = "/" if node.left != self.NIL else " "
                        right = "\\" if node.right != self.NIL else " "
                        link += f"{left}   {right}" + " " * between
                    else:
                        link += "     " + " " * between
                print(link)

        print()

    def print_log(self):
        print("Alterações:")
        for i, msg in enumerate(self.log, 1):
            print(f"{i}° {msg}")
        self.log.clear()
        print()

    # ROTAÇÕES 
    def left_rotate(self, x):
        y = x.right
        self.log.append(f"Rotação à esquerda entre os nós {x.key} e {y.key}")

        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        self.log.append(f"Rotação à direita entre os nós {x.key} e {y.key}")

        x.left = y.right
        if y.right != self.NIL:
            y.right.parent = x

        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    #INSERÇÃO 
    def insert(self, key):
        node = Node(key)
        node.left = self.NIL
        node.right = self.NIL

        parent = None
        current = self.root

        while current != self.NIL:
            parent = current
            current = current.left if key < current.key else current.right

        node.parent = parent

        if parent is None:
            self.root = node
            node.color = "B"
            self.log.append(f"{key} foi inserido como raiz e colorido de preto")
        elif key < parent.key:
            parent.left = node
            self.log.append(f"{key} foi inserido à esquerda de {parent.key} como vermelho")
        else:
            parent.right = node
            self.log.append(f"{key} foi inserido à direita de {parent.key} como vermelho")

        self.fix_insert(node)

        self.print_tree()
        self.print_log()

    def fix_insert(self, z):
        while z.parent and z.parent.color == "R":
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y.color == "R":
                    self.log.append(
                        f"Caso tio vermelho: ({z.parent.key}) e ({y.key}) viraram pretos, "
                        f"({z.parent.parent.key}) virou vermelho"
                    )
                    z.parent.color = "B"
                    y.color = "B"
                    z.parent.parent.color = "R"
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.left_rotate(z)
                    self.log.append(
                        f"Recoloração: ({z.parent.key}) virou preto, "
                        f"({z.parent.parent.key}) virou vermelho"
                    )
                    z.parent.color = "B"
                    z.parent.parent.color = "R"
                    self.right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == "R":
                    self.log.append(
                        f"Caso tio vermelho: ({z.parent.key}) e ({y.key}) viraram pretos, "
                        f"({z.parent.parent.key}) virou vermelho"
                    )
                    z.parent.color = "B"
                    y.color = "B"
                    z.parent.parent.color = "R"
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    self.log.append(
                        f"Recoloração: ({z.parent.key}) virou preto, "
                        f"({z.parent.parent.key}) virou vermelho"
                    )
                    z.parent.color = "B"
                    z.parent.parent.color = "R"
                    self.left_rotate(z.parent.parent)

        self.root.color = "B"
        self.log.append("Raiz garantida como preta")

    #REMOÇÃO 
    def transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def minimum(self, node):
        while node.left != self.NIL:
            node = node.left
        return node

    def delete(self, key):
        z = self.root
        while z != self.NIL and z.key != key:
            z = z.left if key < z.key else z.right

        if z == self.NIL:
            print("Valor não encontrado.")
            return

        self.log.append(f"Remoção do nó {key}")

        y = z
        y_original_color = y.color

        if z.left == self.NIL:
            x = z.right
            self.transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self.transplant(z, z.left)
        else:
            y = self.minimum(z.right)
            y_original_color = y.color
            x = y.right

            if y.parent != z:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == "B":
            self.log.append("Nó preto removido → correção de duplo-preto")
            self.fix_delete(x)

        self.print_tree()
        self.print_log()

    def fix_delete(self, x):
        while x != self.root and x.color == "B":
            if x == x.parent.left:
                w = x.parent.right
                if w.color == "R":
                    self.log.append("Caso irmão vermelho")
                    w.color = "B"
                    x.parent.color = "R"
                    self.left_rotate(x.parent)
                    w = x.parent.right
                if w.left.color == "B" and w.right.color == "B":
                    self.log.append("Caso irmão preto com filhos pretos")
                    w.color = "R"
                    x = x.parent
                else:
                    if w.right.color == "B":
                        self.log.append("Rotação preparatória à direita")
                        w.left.color = "B"
                        w.color = "R"
                        self.right_rotate(w)
                        w = x.parent.right
                    self.log.append("Rotação final à esquerda e recoloração")
                    w.color = x.parent.color
                    x.parent.color = "B"
                    w.right.color = "B"
                    self.left_rotate(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == "R":
                    self.log.append("Caso irmão vermelho")
                    w.color = "B"
                    x.parent.color = "R"
                    self.right_rotate(x.parent)
                    w = x.parent.left
                if w.left.color == "B" and w.right.color == "B":
                    self.log.append("Caso irmão preto com filhos pretos")
                    w.color = "R"
                    x = x.parent
                else:
                    if w.left.color == "B":
                        self.log.append("Rotação preparatória à esquerda")
                        w.right.color = "B"
                        w.color = "R"
                        self.left_rotate(w)
                        w = x.parent.left
                    self.log.append("Rotação final à direita e recoloração")
                    w.color = x.parent.color
                    x.parent.color = "B"
                    w.left.color = "B"
                    self.right_rotate(x.parent)
                    x = self.root
        x.color = "B"


#      MENU 
if __name__ == "__main__":
    rb = RedBlackTree()

    while True:
        print("===== ÁRVORE RUBRO-NEGRA =====")
        print("1 - Inserir")
        print("2 - Remover")
        print("3 - Mostrar árvore")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            valor = int(input("Valor a inserir: "))
            rb.insert(valor)

        elif op == "2":
            valor = int(input("Valor a remover: "))
            rb.delete(valor)

        elif op == "3":
            rb.print_tree()

        elif op == "0":
            break

        else:
            print("Opção inválida.")
