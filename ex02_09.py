def kiem_rta_so_nguyen_t0(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) +1):
        if n&i==0:
            return False
    return True
number = int(input('Nhập vào số cần kiểm tra: '))
if kiem_rta_so_nguyen_t0(number):
    print(number,'la số nguyên tố:')
else:
    print(number, 'Không phải là số nguyên tố.')