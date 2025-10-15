import csv

contacts = []

def add_contact(first_name, last_name, phone, address):
    contact = {
        'first_name': first_name,
        'last_name': last_name,
        'phone': phone,
        'address': address
    }
    contacts.append(contact)
    print(f"مخاطب {first_name} {last_name} اضافه شد.")

def remove_contact(first_name):
    global contacts
    contacts = [c for c in contacts if c['first_name'] != first_name]
    print(f"مخاطب با شماره {first_name} حذف شد.")    

def save_to_csv(filename):
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ['first_name', 'last_name', 'phone', 'address']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for contact in contacts:
            writer.writerow(contact)
    print(f"تمام مخاطب‌ها در فایل {filename} ذخیره شدند.")

# مثال استفاده:
add_contact("ALI","MAMAD","09123456789","TEHRAN")
add_contact( "ZAHRA","ZOHRE","0935123455","RASHT")

remove_contact('ZAHRA')

save_to_csv('contacts.csv')
