



class Menu:
    def __init__(self ,name ,price):
        self.name = name
        self.price = price
    def display(self):
        
        print(f" {self.name} ราคา {self.price} บาท")
class Order:
    def __init__(self):
        self.order_list = []
    def add_order(self ,menu):
        self.order_list.append(menu)
    def calculate_total(self):
        total = 0
        for item in self.order_list:
            total += item.price
        return total
    def show_receipt(self):
        print("รายการที่สั่ง : ")
        for item in self.order_list:
            item.display()
        print(f"ราคาทั้งหมดที่ต้องชำระ {self.calculate_total()} บาท ")


menu1 = Menu("อเมริกาโน่", 60)
menu2 = Menu("ลาเต้", 65)
menu3 = Menu("มัทฉะลาเต้", 70)
menus = [menu1, menu2, menu3]

def inorder():
    print("เมนู:")
    for item in  menus:
        item.display()
    print("ระบุ 0 เพือสั่งรายการเครื่องดืม")

inorder()
order = Order()
while True:
    try:
        choice = int(input("กรุณาระบุเมนู : "))
        
        if choice in [1, 2, 3]:
            index = choice - 1
            order.add_order(menus[index]) 
            
            print(f"เพิ่ม {menus[index].name} เรียบร้อยครับ") 
        
        elif choice == 0:
            order.show_receipt()
            break
        else:
            print("กรุณาระบุเฉพาะ รายการที่แสดงครับ")
    except ValueError:
        print("กรุณาระบุเป็นตัวเลขครับ")


    
        
    
    



