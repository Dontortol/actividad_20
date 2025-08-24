class Employee:
    def __init__(self, name, position, e_code, salary=0):
        self.name = name
        self.position = position
        self.__salary = salary
        self.__e_code = e_code

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, new_salary):
        if new_salary >= 0:
            self.__salary = new_salary
        else:
            print("Debe ser un salario positivo")

    @property
    def e_code(self):
        return self.__e_code

    @e_code.setter
    def e_code(self, new_e_code):
        if len(str(new_e_code)) == 6:
            self.__e_code = new_e_code
        else:
            print("El codigo debe tener 6 digitos")

    def pay_day(self, amount):
        if amount >= 0:
            self.__salary += amount
            print(f"El salario del empleado: {self.name} es de {self.salary}")
        else:
            print("Debe ser un salario positivo, no sea tacaño")

class Department:
    def __init__(self, d_name, d_code, employees):
        self.d_name = d_name
        self.__d_code = d_code
        self.__employees = employees

    @property
    def d_code(self):
        return self.__d_code

    @d_code.setter
    def d_code(self, new_d_code):
        if len(str(new_d_code)) == 6:
            self.__d_code += new_d_code
            print("Se ha creado el codigo de la empresa")
        else:
            print("El codigo debe tener 6 digitos")

    @property
    def employees(self):
        return self.__employees

    @employees.setter
    def employees(self, new_employees):
        if new_employees > 0:
            self.__employees = new_employees
            print("Se ha agregado los empleados")
        else:
            print("Debe ser un numero mayor a cero")

class Company:
    def __init__(self, c_name, c_code, departments):
        self.c_name = c_name
        self.__c_code = c_code
        self.__departments = departments

    @property
    def c_code(self):
        return self.__c_code

    @c_code.setter
    def c_code(self, new_c_code):
        if len(str(new_c_code)) == 6:
            self.__c_code = new_c_code
            print("Se ha registrado el codigo")
        else:
            print("El codigo debe tener 6 digitos")

    @property
    def departments(self):
        return self.__departments

    @departments.setter
    def departments(self, new_departments):
        if new_departments > 0:
            self.__departments += new_departments
            print("Se ha agregado los departamentos")
        else:
            print("Debe ser un numero mayor a cero")

def add_employe(emp):
    name = input("Ingrese su nombre: ").lower()
    position = input("Ingrese el cargo del empleado: ").lower()
    while True:
        e_codes = input("Ingrese el codigo del empleado: ").lower()
        if e_codes in emp:
            print("Ya existe ese codigo, debe ser uno diferente")
        else:
            print("Empleado creado")
            break
    while True:
        try:
            salary = int(input("Ingrese el salario del empleado: "))
            if salary <= 0:
                print("Debe ser un salario positivo")
            else:
                emp[e_codes] = Employee(name, position, e_codes, salary)
                break
        except ValueError:
            print("Debe ser un numero entero")

def add_department(depart):
    name = input("Ingrese el nombre del departamento: ").lower()
    while True:
        d_codes = input("Ingrese el codigo del departamento: ").lower()
        if d_codes in depart:
            print("Ya existe ese codigo")
        else:
            print("Codigo creado")
            break
    while True:
        try:
            emplo = int(input("Ingrese la cantidad de empleados: "))
            if emplo <= 0:
                print("Debe ser un numero mayor a cero")
            else:
                print("Departamento creado")
                depart[d_codes] = Department(name, d_codes, emplo)
        except ValueError:
            print("Debe ser un numero entero")

def add_company(compa):
    name = input("Ingrese el nombre de la empresa: ").lower()
    while True:
        c_codes = input("Ingrese el codigo del empresa: ").lower()
        if c_codes in compa:
            print("Ya existe ese codigo")
        else:
            print("Codigo creado")
            break
    while True:
        dept = int(input("Ingrese cantidad de departamentos: "))
        if dept <= 0:
            print("Debe ser un numero mayor a cero")
        else:
            print("Empresa creada")
            compa[c_codes] = Company(name, c_codes, dept)
            break

def show(emp, depart, company):
    print("1. Ver empleados\n"
          "2. Ver departamentos\n"
          "3. ver empresas\n")
    select = input("Selecciones una de las siguientes opciones: ")
    match select:
        case "1":
            if not emp:
                print("No hay empleados")
            else:
                for a, c in emp.items():
                    print(f"Empleado {a}: {c.name}, cargo: {c.position}")
        case "2":
            if not depart:
                print("No hay departamentos")
            else:
                for d, de in depart.items():
                    print(f"Departamento {d}: {de.name}, cantidad de empleados {de.emplo}\n")
        case "3":
            if not company:
                print("No hay empresas")
            else:
                for c, comp in company.items():
                    print(f"Empresa {c}: {comp.name}, cantidad de departamentos {comp.dept}\n")

def menu():
    emp = {}
    depart = {}
    compa = {}
    while True:
        print("Bienvenido al sistema\n"
              "1. Agregar Empleado\n"
              "2. Agregar Departamento\n"
              "3. Agregar Empresa\n"
              "4. Ver\n"
              "5. salir")
        select = input("Ingrese una de las siguientes opciones: ")
        match select:
            case "1":
                add_employe(emp)
            case "2":
                add_department(depart)
            case "3":
                add_company(compa)
            case "4":
                show(emp, depart, compa)
            case "5":
                print("Saliendo del sistema")
                break
            case _:
                print("Opcion fuera del rango")

menu()