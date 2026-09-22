# Tugas Praktikum Mandiri - Minggu Ke-5
# Sistem Data Karyawan Sederhana


class Employee:
    # class untuk merepresentasikan data seorang karyawan
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    # method untuk menampilkan informasi karyawan
    def display_info(self):
        print(f"Nama    : {self.name}")
        print(f"Jabatan : {self.position}")
        print(f"Gaji    : Rp{self.salary:,}")
        print("-" * 30)


class Company:
    # class untuk mengelola data karyawan dalam sebuah perusahaan
    def __init__(self, name):
        self.name = name

        # private attribute: menyimpan kumpulan object Employee
        self.__employees = []

    # method untuk menambahkan employee ke dalam list
    def add_employee(self, employee):

        # validasi: memastikan object yang dimasukkan adalah instance dari Employee
        if isinstance(employee, Employee):
            self.__employees.append(employee)
            print(f"{employee.name} berhasil ditambahkan.")
        else:
            print("Gagal! Object yang dimasukkan bukan Employee.")

    # private method untuk menghitung total gaji seluruh employee
    def __calculate_payroll(self):
        total = 0

        for employee in self.__employees:
            total += employee.salary

        return total

    # method untuk menampilkan seluruh data employee dan total payroll
    def show_employees(self):
        print(f"\nDaftar Karyawan {self.name}")
        print("=" * 30)

        for employee in self.__employees:
            employee.display_info()

        # memanggil private method untuk mendapatkan total payroll
        total_payroll = self.__calculate_payroll()
        print(f"Total Payroll: Rp{total_payroll:,}")


# membuat object Employee
employee1 = Employee("Anggun", "Programmer", 5000000)
employee2 = Employee("Tasya", "Desainer", 4500000)
employee3 = Employee("Velin", "Manager", 6000000)

# membuat object Company
company = Company("Tech Company")

# menambahkan setiap object Employee ke dalam Company
company.add_employee(employee1)
company.add_employee(employee2)
company.add_employee(employee3)

# pengujian validasi dengan memasukkan object yang bukan Employee
company.add_employee("Jovee")

# menampilkan seluruh data karyawan dan total payroll
company.show_employees()