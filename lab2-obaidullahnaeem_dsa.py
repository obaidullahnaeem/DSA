from abc import ABC,abstractmethod
class FoodOrder(ABC):
    def __init__(self,order_id,customer_name,total_amount,status):
        self._order_id=order_id
        self._name=customer_name
        self._total_amount=float(total_amount)
        self.__status=status
    
    def get_status(self):  #### private attribute isnt accessed directly 
        return self.__status
    def set_status(self,new_status):
        status_values=["Pending","Preparing","Delivered","Cancelled"]        
        if new_status in status_values:
            self.__status=new_status
        else:
            print("status cant changed")
            return 
    @abstractmethod
    def calculate_total(self):
        pass
    @abstractmethod
    def get_order_details(self):
        pass
class DineInOrders(FoodOrder):
    def __init__(self,table_num,waiter_name,order_id,customer_name,total_amount,status ):
        self.table_num=table_num
        self.waiter_name=waiter_name
        super().__init__(order_id,customer_name,total_amount,status)
    
    def calculate_total(self):
        return    self._total_amount*1.1 
    
    def get_order_details(self):
        return f"Name: {self._name} has ordered {self._order_id} for amount {self._total_amount} at table number {self.table_num} served by waiter {self.waiter_name}"
    
class DeliverOrder(FoodOrder):
    def  __init__(self,delivery_distance,delivery_type ,order_id, customer_name, total_amount, status):
        self.delivery=delivery_distance
        self.type=delivery_type
        super().__init__(order_id, customer_name, total_amount, status)  
    
    def calculate_total(self):
        if self.type== "normal":
            return f"Total amount with delivery:{(self._total_amount)+(self.delivery*50)}pkr."  
        else:
            return f"Total amount with Express delivery:{(self._total_amount)+(self.delivery*100)} pkr."  
    def get_order_details(self):
        return f"Name: {self._name} has ordered {self._order_id} for amount {self._total_amount} with delivery distance {self.delivery} and delivery type {self.type}"
    
class FoodDeliverySystem:
    def __init__(self):
        self.orders=[]
    
    def add_order(self,order):
        self.orders.append(order)
    
    def show_all_orders(self):
        for order in self.orders:
            print(order.get_order_details())
            print(f"Status: {order.get_status()}")
            print(f"Total Amount: {order.calculate_total()}")

    def update_order_status(self,order_id,new_status):
        for order in self.orders:
            if order._order_id == order_id:
                order.set_status(new_status)
                return
        print(f"Order {order_id} not found.")
def main():
    system=FoodDeliverySystem()
    order1=DineInOrders(5,"Ali",101,"Obaid",500,"Pending")
    order2=DeliverOrder(10,"normal",102,"Naeem",300,"Preparing")
    
    system.add_order(order1)
    system.update_order_status(1,"Preparing")
    system.add_order(order2)

    system.show_all_orders()   

if __name__ == "__main__":
    main()  
