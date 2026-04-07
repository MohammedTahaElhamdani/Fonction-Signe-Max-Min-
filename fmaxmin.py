def signe(A,B):
    if A * B > 0:
        print("Les valeurs de A et B ont le meme signe.")
    else :
        print("Les valeurs de A et B ont deux signes differents.")

        
    

def maximum ( A , B ) :
    m = 0
    if A > B:
        return A
    else:
        return B

def minimum ( A , B ) : 
    m = 0
    if A < B:
        return A
    else:
        return B
A = int(input("Veuillez saisir la valeur de A:"))
B = int(input("Veuillez saisir la valeur de B:"))
signe( A,B )
print("La valeur minimale est",minimum(A,B))
c = maximum(A,B)
print("La valeur maximal est",c)


