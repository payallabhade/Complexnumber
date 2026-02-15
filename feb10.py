# feb10
# complex datatype:
# for mathematical computations we nee complex datatype
# image,video processing
# var = 10+ 5j
# a->real part
# b->imag part of complex number
# j->root -1
# var = 0b1010
# print(var)
# x =0b1110   # internally binary ,hexadecimal,octal convert into decimal
# print(x)
# c1 = bin(26) 
# print(c1)
# var=0o1231
# print(type(var))
# # hexadecimal
# a=0xFace
# print(a)
# d =1
# r1=bin(d)
# print(r1)
# d = 19
# r2=hex(d)
# print(r2)
# r3=oct(d)
# print(type(r3))
# r4=int(bin(6))
# print(r1+r4)

# i1 =int("0b1",2)
# i2= int("0b110",2)
# i3=i1+i2
# r5=bin(i3)
# print(r5)
# c4=complex(0o1234,0xface)
# print(c4)





# ----------------------------------HOMEWORK------------------------------
#  1.accept decimal numbers from console/terminal and convert that  into binary octal ,dexadecimalno.
# and display back on terminal
# num =int(input("Enter any decimal number:"))
# b=bin(num)
# print("the binary number :",(b))
# o=oct(num)
# print("the octal number :"o)
# h=hex(num)
# print( "the hexadecimal number :"h)

# 2.Accept binary ,octal or hexadecimal from the user and convert it into decimal 
# and display back on terminal
number = input("Enter the binary number:")
print("The decimal number is:",int(number,2))
number = input("Enter the octal number:")
print("The decimal number is:",int(number,8))
number = input("Enter the hexadecimal number:")
print("The decimal number is:",int(number,16))


