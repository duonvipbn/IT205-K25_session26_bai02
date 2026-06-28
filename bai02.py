'''
(1) Phân tích lỗi (Code Review)
Câu 1: Lỗi AttributeError ở bài trước
Lớp con Warrior định nghĩa lại __init__ đã ghi đè hoàn toàn hàm khởi tạo của Character mà không gọi super().__init__(). Đối tượng không được khởi tạo các thuộc tính name, hp, attack_power.

Cú pháp thiếu: super().__init__(name, hp, attack_power).

Câu 2: Cách gọi không dùng super()
Gọi trực tiếp qua tên lớp cha và truyền self: Character.__init__(self, name, hp, attack_power).

Câu 3: Lỗi toán tử >
Tên lỗi: TypeError.

Nguyên nhân: Python không tự hiểu tiêu chí so sánh giữa 2 đối tượng phức tạp (custom object) nếu lập trình viên không định nghĩa trước.

Câu 4: Magic method cho toán tử >
Dunder method: __gt__.

Số tham số: 2 tham số (self và other).

(2) Sửa lỗi (Refactoring Source Code)
Python
'''
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        if isinstance(other, Warrior):
            return self.get_total_power() > other.get_total_power()
        return NotImplemented

if __name__ == "__main__":
    w1 = Warrior("Arthur", 1000, 150, 50)
    w2 = Warrior("Lancelot", 900, 180, 10)

    print(f"Chiến binh {w1.name} xuất trận!")

    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")