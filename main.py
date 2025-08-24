class Employee:
    def __init__(self, name, position, e_code, salary=0):
        self.name = name
        self._position = position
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
