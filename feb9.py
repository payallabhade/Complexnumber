# #float is one of the fundamental data type
# #value with decimal points is nothing but float
# petrol_price = 101.34
# print(type(petrol_price))
# overs = 20.4
# print(type(overs)) 
# bank_balance = 34000.00
# print(type(bank_balance))

#bool datatype: fundatmental datatype in python
#for logical represenation of data we use boolean(True and False)
is_present =  True
print(type(is_present))
is_active = True
res = is_present+is_active
print(res)   # 2; because internal value  of True is 1+1=2
print(type(res))
print(id(res))
data  = float(True)
print(data)
print(id(data))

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

i1 =int("0b1",2)
i2= int("0b110",2)
i3=i1+i2
r5=bin(i3)
print(r5)
c4=complex(0o1234,0xface)
print(c4)
#  1.accept decimal numbers from console/terminal and convert that  into binary octal ,dexadecimalno.
# and display back on terminal


# 2.Accept binary ,octal or hexadecimal from the user and convert it into decimal and display back on terminal
# 

 