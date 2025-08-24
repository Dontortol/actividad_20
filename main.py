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


