class Kodnest:
    def __init__(self,emp_id):
        self.emp_id=emp_id

    def work(self):
        print(self.emp_id,'is working')

def main():
    k1=Kodnest(101)
    k2=Kodnest(203)
    k2.work()
    print('Emp id of k1',k1.emp_id)
    print('Emp id of k2',k2.emp_id)

main()
