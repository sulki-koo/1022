def reverse(my_string: str):
    return my_string[::-1]

# print(reverse("jaron"))

# n = int(input())
# for i in range(1, n + 1):
#     print('*' * i)

# n = int(input())  
# for i in range(1, n + 1):
#     print(' ' * (n - i) + '*' * i)
    
# n = int(input())
# for i in range(1, n + 1):
#     print(' ' * (n - i) + '*' * (2 * i - 1))
    

def even_odd_counter(num_list):
    even = 0
    odd = 0
    for i in num_list:
        if(i % 2 == 0):
            even += 1
        else: 
            odd += 1
    return [even, odd]

# print(even_odd_counter([1, 2, 3, 4, 5]))

def repeat(my_string, n):
    result = ""
    for ch in my_string:
        result += ch * n
    return result

print(repeat("hello", 3))