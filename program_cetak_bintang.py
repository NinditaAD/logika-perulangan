for i in range(0,5):
    for j in range(0,i+1):
        print("*",end="")
    print()

# i = 0, j = range(0,1) --> [0], j = 0, cetak bintang sekali ---> *

# i = 1, j = range(0,2) --> [0,1], j = 0, cetak bintang sekali --->
# i = 1, j = range(0,2) --> [0,1], j = 1, cetak bintang sekali --->

# i = 2, j = range(0,3) --> [0,1,2], j = 0, cetak bintang sekali --->
# i = 2, j = range(0,3) --> [0,1,2], j = 1, cetak bintang sekali --->
# i = 2, j = range(0,3) --> [0,1,2], j = 2 cetak bintang sekali --->
