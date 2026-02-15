# # # string
# # it is one of the fundamental datatype  .. anything we write in '',"",''' ''' ,""" """is a String


# # memory is in the form of array
# var = 'a'
# print(type(var))
# # Q how to access the elements from the string?
# # --> index and slicing
# # py supports 0 base indexing 
# # indexing is used to accesss single character from the string 
# # two type of indexing  in python.--->  a.Forward indexing b.Backward indexing


# var1 ="Instagram"
# print(var1[3])
# print(len(var1))
# print(var1[-1])
# print(var1[6])
# print(var1.count('a'))
# print(len(var1)//2) # to find the index of the centre/middle element.
# print(var1[12])--> produced an error called as index error...string index out of range. 

# task------------------------->
''' accept any string from the console
1.Display length string
2.display first and last index of string
3.accept any index from the user and display character at that index'''  


# 1.Display length of string 
# str = input("Enter any string:")
# print("the length of string is",len(str))

# 2.display first and last index of string
str = input("Enter any string:")
print(str[0])
print("last index is :",len(str)-1)

# 3.accept any index from the user and display character at that index
# str = input("Enter any string:")
# indx = int(input("Enter any index:"))
# print(str[indx])
