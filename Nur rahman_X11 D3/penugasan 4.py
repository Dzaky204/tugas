import turtle

# fungsi fibonacci
def fib(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a

# fungsi gambar tree
def fib_tree(t, n, angle):
    if n <= 1:
        return
    
    length = fib(n) * 5  # skala panjang cabang
    t.forward(length)

    # cabang kiri
    t.left(angle)
    fib_tree(t, n-1, angle)

    # cabang kanan
    t.right(2 * angle)
    fib_tree(t, n-2, angle)

    # kembali ke posisi awal
    t.left(angle)
    t.backward(length)

# setup turtle
screen = turtle.Screen()
t = turtle.Turtle()
t.left(90)
t.speed(0)
t.color("green")

# mulai gambar
fib_tree(t, 8, 30)

turtle.done()