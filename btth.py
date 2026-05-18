import random

print('--- Nhap thong tin benh nhan ---')
name = input('Nhap ten benh nhan: ')
gender = input('Gioi tinh: ')
year_of_birth = int(input('Nam sinh: '))
phone_number = input('So dien thoai: ')
email = input('Email: ')
symtom = input('Trieu chung: ')
fee = float(input('Chi phi kham: '))

patient_id = 'BN' + str(year_of_birth) + str(random.randint(100, 999))

print('--- THE BENH NHAN ---')
print(f'Ma BN: {patient_id}')
print(f'Ten: {name} {type(name)}')
print(f'Gioi tinh: {gender} {type(gender)}')
print(f'Nam sinh: {year_of_birth} {type(year_of_birth)}')
print(f'Dien thoai: {phone_number} {type(phone_number)}')
print(f'Email: {email} {type(email)}')
print(f'Trieu chung: {symtom} {type(symtom)}')
print(f'Chi phi: {fee} {type(fee)}')