class Table:

    @staticmethod
    def calculate_table(num):
        
          for i in range(1,11):
              print(f"{num}*{i}={num*i}")
              
              
Table.calculate_table(int(input("Enter the number")))
