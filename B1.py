from abc import ABC, abstractmethod


# =====================================================
# ABSTRACT BASE CLASS
# =====================================================
class BaseEmployee(ABC):
    """
    Lớp trừu tượng đại diện cho mọi nhân sự.
    Không được phép khởi tạo trực tiếp.
    """

    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, employee_code, full_name):
        self.employee_code = employee_code

        # private attribute
        self.__working_hours = 0

        # sử dụng setter
        self.full_name = full_name

    # -------------------------------------------------
    # Property cho working_hours
    # Chỉ cho đọc, không cho sửa trực tiếp
    # -------------------------------------------------
    @property
    def working_hours(self):
        return self.__working_hours

    # -------------------------------------------------
    # Property + Setter chuẩn hóa tên
    # -------------------------------------------------
    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        self.__full_name = " ".join(value.strip().upper().split())

    # -------------------------------------------------
    # Method nội bộ để tăng giờ làm việc
    # -------------------------------------------------
    def add_working_hours(self, hours):

        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.__working_hours += hours

    # =================================================
    # ABSTRACT METHODS
    # =================================================
    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    # =================================================
    # OVERLOADING
    # =================================================

    def __add__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented

        return self.working_hours + other.working_hours

    def __lt__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented

        return self.working_hours < other.working_hours

    # =================================================
    # STATIC METHOD
    # =================================================

    @staticmethod
    def validate_employee_code(emp_code):

        return (
                emp_code.startswith("RKE")
                and len(emp_code) == 10
        )

    # =================================================
    # CLASS METHOD
    # =================================================

    @classmethod
    def update_base_salary_rate(cls, new_rate):

        if new_rate <= 0:
            raise ValueError("Mức lương cơ sở phải > 0")

        cls.base_salary_rate = new_rate


# =====================================================
# LECTURER
# =====================================================
class Lecturer(BaseEmployee):

    def __init__(self, employee_code, full_name):

        super().__init__(
            employee_code,
            full_name
        )

        self.teaching_slots = 0
        self.kpi_progress = 0

    def conduct_class(self):

        self.teaching_slots += 1

        # +2 giờ
        self.add_working_hours(2)

    def update_kpi(self, progress):

        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.kpi_progress = progress

    def calculate_salary(self):

        return (
                self.working_hours *
                BaseEmployee.base_salary_rate
                +
                self.teaching_slots * 500000
        )


# =====================================================
# ADMISSION STAFF
# =====================================================
class AdmissionStaff(BaseEmployee):

    def __init__(
            self,
            employee_code,
            full_name,
            kpi_target=100000000
    ):

        super().__init__(
            employee_code,
            full_name
        )

        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def update_kpi(self, progress):

        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.revenue_generated += progress

    def calculate_salary(self):

        return (
                self.working_hours *
                BaseEmployee.base_salary_rate
                +
                self.revenue_generated * 0.05
        )


# =====================================================
# HYBRID MANAGER
# =====================================================
class HybridManager(
    Lecturer,
    AdmissionStaff
):

    def __init__(
            self,
            employee_code,
            full_name
    ):

        BaseEmployee.__init__(
            self,
            employee_code,
            full_name
        )

        self.teaching_slots = 0
        self.revenue_generated = 0
        self.kpi_target = 100000000
        self.kpi_progress = 0

    def update_kpi(self, progress):

        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.revenue_generated += progress

    def calculate_salary(self):

        return (
                self.working_hours *
                BaseEmployee.base_salary_rate
                +
                self.teaching_slots * 500000
                +
                self.revenue_generated * 0.05
        )


# =====================================================
# DUCK TYPING
# =====================================================
class VietcombankCorporateService:

    def transfer_salary(
            self,
            employee,
            amount
    ):

        print(
            "[VCB] Chuyển khoản thành công "
            f"{amount:,.0f} VND "
            f"đến {employee.employee_code}"
        )


class TechcombankCorporateService:

    def transfer_salary(
            self,
            employee,
            amount
    ):

        print(
            "[TCB] Chuyển khoản thành công "
            f"{amount:,.0f} VND "
            f"đến {employee.employee_code}"
        )


def execute_payroll(
        payment_service,
        employee,
        amount
):
    """
    Duck Typing:
    Chỉ cần có transfer_salary()
    """

    try:

        payment_service.transfer_salary(
            employee,
            amount
        )

    except AttributeError:

        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp "
            "không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật"
        )


# =====================================================
# SHOW INFO
# =====================================================
def show_employee_info(emp):

    print("\n--- THÔNG TIN NHÂN SỰ ---")

    print(
        f"Loại: {type(emp).__name__}"
    )

    print(
        f"Tổ chức: {emp.company_name}"
    )

    print(
        f"Mã: {emp.employee_code}"
    )

    print(
        f"Họ tên: {emp.full_name}"
    )

    print(
        f"Giờ làm việc: {emp.working_hours}"
    )

    if hasattr(emp, "teaching_slots"):
        print(
            f"Số ca dạy: {emp.teaching_slots}"
        )

    if hasattr(emp, "revenue_generated"):
        print(
            f"Doanh số: {emp.revenue_generated:,.0f}"
        )

    print("\nMRO:")

    for cls in type(emp).mro():
        print(cls.__name__)


# =====================================================
# MENU
# =====================================================
employees = []
current_employee = None

while True:

    print("\n===== RIKKEI EDUCATION HR =====")
    print("1. Tuyển dụng")
    print("2. Xem thông tin")
    print("3. Cập nhật KPI")
    print("4. Tính lương")
    print("5. Overloading")
    print("6. Giải ngân")
    print("7. Thoát")

    choice = input("Chọn: ")

    # =================================================
    # TUYỂN DỤNG
    # =================================================
    if choice == "1":

        print("\n1. Lecturer")
        print("2. Admission Staff")
        print("3. Hybrid Manager")

        role = input("Chọn loại: ")

        code = input(
            "Nhập mã nhân sự: "
        )

        if not BaseEmployee.validate_employee_code(code):
            print(
                "Mã nhân sự không hợp lệ!"
            )
            continue

        name = input(
            "Nhập họ tên: "
        )

        if role == "1":

            emp = Lecturer(
                code,
                name
            )

        elif role == "2":

            emp = AdmissionStaff(
                code,
                name
            )

        elif role == "3":

            emp = HybridManager(
                code,
                name
            )

        else:
            print("Loại không hợp lệ")
            continue

        employees.append(emp)

        current_employee = emp

        print(
            f"Tuyển dụng thành công: "
            f"{emp.full_name}"
        )

    # =================================================
    # XEM THÔNG TIN
    # =================================================
    elif choice == "2":

        if current_employee is None:
            print("Chưa có nhân sự")
            continue

        show_employee_info(
            current_employee
        )

    # =================================================
    # KPI
    # =================================================
    elif choice == "3":

        if current_employee is None:
            print("Chưa có nhân sự")
            continue

        print("\n1. Conduct Class")
        print("2. Update KPI")

        action = input("Chọn: ")

        try:

            if (
                    action == "1"
                    and isinstance(
                        current_employee,
                        (Lecturer, HybridManager)
                    )
            ):

                current_employee.conduct_class()

                print("Đã ghi nhận ca dạy")

            elif action == "2":

                value = float(
                    input("Nhập giá trị: ")
                )

                current_employee.update_kpi(
                    value
                )

                print(
                    "Cập nhật KPI thành công"
                )

        except Exception as e:
            print(e)

    # =================================================
    # TÍNH LƯƠNG
    # =================================================
    elif choice == "4":

        if current_employee is None:
            print("Chưa có nhân sự")
            continue

        salary = (
            current_employee.calculate_salary()
        )

        print(
            f"Lương: {salary:,.0f} VND"
        )

    # =================================================
    # OVERLOADING
    # =================================================
    elif choice == "5":

        if len(employees) < 2:
            print(
                "Cần ít nhất 2 nhân sự"
            )
            continue

        for i, emp in enumerate(employees):
            print(
                i,
                emp.full_name
            )

        idx = int(
            input("Chọn nhân sự đối ứng: ")
        )

        other = employees[idx]

        print(
            "So sánh (__lt__):",
            current_employee < other
        )

        print(
            "Tổng giờ (__add__):",
            current_employee + other
        )

    # =================================================
    # DUCK TYPING
    # =================================================
    elif choice == "6":

        if current_employee is None:
            print("Chưa có nhân sự")
            continue

        amount = float(
            input("Nhập số tiền: ")
        )

        print("1. VCB")
        print("2. TCB")

        bank = input("Chọn: ")

        if bank == "1":
            service = VietcombankCorporateService()

        else:
            service = TechcombankCorporateService()

        execute_payroll(
            service,
            current_employee,
            amount
        )

    elif choice == "7":

        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ")