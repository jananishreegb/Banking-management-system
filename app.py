class Account:
    def __init__(self, acc_num, name, balance=0):
        self.acc_num = acc_num
        self.name = name
        self._balance = balance
        self.transactions = []
    
    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return False
        self._balance += amount
        self.transactions.append(f"Deposited: ${amount:.2f}")
        print(f"${amount:.2f} deposited successfully!")
        return True
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return False
        if amount > self._balance:
            print("Insufficient balance!")
            return False
        self._balance -= amount
        self.transactions.append(f"Withdrawn: ${amount:.2f}")
        print(f"${amount:.2f} withdrawn successfully!")
        return True
    
    def get_balance(self):
        return self._balance
    
    def show_details(self):
        print(f"\nAccount Number: {self.acc_num}")
        print(f"Account Holder: {self.name}")
        print(f"Balance: ${self._balance:.2f}")
    
    def show_transactions(self):
        if len(self.transactions) == 0:
            print("No transactions yet!")
            return
        print("\nTransaction History:")
        for t in self.transactions:
            print(f"  - {t}")

class SavingsAccount(Account):
    def __init__(self, acc_num, name, balance=0):
        super().__init__(acc_num, name, balance)
        self.interest_rate = 4.5
        self.min_balance = 500
    
    def withdraw(self, amount):
        if self._balance - amount < self.min_balance:
            print(f"Minimum balance of ${self.min_balance} required!")
            return False
        return super().withdraw(amount)
    
    def add_interest(self):
        interest = (self._balance * self.interest_rate) / 100
        self._balance += interest
        self.transactions.append(f"Interest Added: ${interest:.2f}")
        print(f"Interest of ${interest:.2f} added!")
    
    def show_details(self):
        super().show_details()
        print(f"Account Type: Savings")
        print(f"Interest Rate: {self.interest_rate}%")
        print(f"Minimum Balance: ${self.min_balance}")

class CurrentAccount(Account):
    def __init__(self, acc_num, name, balance=0):
        super().__init__(acc_num, name, balance)
        self.overdraft_limit = 1000
        self.charges = 0
    
    def withdraw(self, amount):
        if amount > self._balance + self.overdraft_limit:
            print(f"Overdraft limit of ${self.overdraft_limit} exceeded!")
            return False
        if amount > self._balance:
            self.charges += 10
            self.transactions.append(f"Overdraft charge: $10")
        self._balance -= amount
        self.transactions.append(f"Withdrawn: ${amount:.2f}")
        print(f"${amount:.2f} withdrawn successfully!")
        return True
    
    def show_details(self):
        super().show_details()
        print(f"Account Type: Current")
        print(f"Overdraft Limit: ${self.overdraft_limit}")
        print(f"Total Charges: ${self.charges}")

class Customer:
    def __init__(self, cust_id, name, phone):
        self.cust_id = cust_id
        self.name = name
        self.phone = phone
        self.accounts = []
    
    def add_account(self, account):
        self.accounts.append(account)
    
    def show_info(self):
        print(f"\nCustomer ID: {self.cust_id}")
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"Total Accounts: {len(self.accounts)}")

class Bank:
    bank_name = "MyBank"
    branch = "Main Branch"
    
    def __init__(self):
        self.customers = []
        self.accounts = []
        self.acc_counter = 1000
    
    def create_customer(self, name, phone):
        cust_id = f"CUST{len(self.customers) + 1}"
        customer = Customer(cust_id, name, phone)
        self.customers.append(customer)
        print(f"Customer {name} registered with ID: {cust_id}")
        return customer
    
    def create_account(self, customer, acc_type, initial_deposit):
        self.acc_counter += 1
        acc_num = f"ACC{self.acc_counter}"
        
        if acc_type == "savings":
            if initial_deposit < 500:
                print("Minimum $500 required for savings account!")
                return None
            account = SavingsAccount(acc_num, customer.name, initial_deposit)
        elif acc_type == "current":
            account = CurrentAccount(acc_num, customer.name, initial_deposit)
        else:
            print("Invalid account type!")
            return None
        
        customer.add_account(account)
        self.accounts.append(account)
        print(f"{acc_type.title()} account created with number: {acc_num}")
        return account
    
    def find_account(self, acc_num):
        for acc in self.accounts:
            if acc.acc_num == acc_num:
                return acc
        return None
    
    def find_customer(self, cust_id):
        for cust in self.customers:
            if cust.cust_id == cust_id:
                return cust
        return None
    
    def transfer_money(self, from_acc, to_acc, amount):
        sender = self.find_account(from_acc)
        receiver = self.find_account(to_acc)
        
        if sender == None:
            print("Sender account not found!")
            return False
        if receiver == None:
            print("Receiver account not found!")
            return False
        
        if sender.withdraw(amount):
            receiver.deposit(amount)
            sender.transactions.append(f"Transferred to {to_acc}: ${amount:.2f}")
            receiver.transactions.append(f"Received from {from_acc}: ${amount:.2f}")
            print(f"Transfer of ${amount:.2f} successful!")
            return True
        return False
    
    @staticmethod
    def calculate_loan_emi(principal, rate, months):
        monthly_rate = rate / (12 * 100)
        emi = (principal * monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1)
        return emi
    
    @classmethod
    def show_bank_info(cls):
        print(f"\n{cls.bank_name} - {cls.branch}")
        print("=" * 40)
    
    def show_all_accounts(self):
        if len(self.accounts) == 0:
            print("No accounts in the bank!")
            return
        print("\nAll Accounts:")
        for acc in self.accounts:
            print(f"  {acc.acc_num} - {acc.name} - ${acc.get_balance():.2f}")

def main():
    bank = Bank()
    
    while True:
        print("\n" + "=" * 50)
        Bank.show_bank_info()
        print("1. Register Customer")
        print("2. Create Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Transfer Money")
        print("7. Show Account Details")
        print("8. Show Transaction History")
        print("9. Add Interest (Savings Only)")
        print("10. Calculate Loan EMI")
        print("11. Show All Accounts")
        print("12. Exit")
        print("=" * 50)
        
        choice = input("\nEnter choice: ")
        
        if choice == "1":
            name = input("Customer Name: ")
            phone = input("Phone Number: ")
            bank.create_customer(name, phone)
        
        elif choice == "2":
            cust_id = input("Customer ID: ")
            customer = bank.find_customer(cust_id)
            if customer == None:
                print("Customer not found!")
                continue
            acc_type = input("Account Type (savings/current): ").lower()
            amount = float(input("Initial Deposit: $"))
            bank.create_account(customer, acc_type, amount)
        
        elif choice == "3":
            acc_num = input("Account Number: ")
            account = bank.find_account(acc_num)
            if account:
                amount = float(input("Amount to deposit: $"))
                account.deposit(amount)
            else:
                print("Account not found!")
        
        elif choice == "4":
            acc_num = input("Account Number: ")
            account = bank.find_account(acc_num)
            if account:
                amount = float(input("Amount to withdraw: $"))
                account.withdraw(amount)
            else:
                print("Account not found!")
        
        elif choice == "5":
            acc_num = input("Account Number: ")
            account = bank.find_account(acc_num)
            if account:
                print(f"Current Balance: ${account.get_balance():.2f}")
            else:
                print("Account not found!")
        
        elif choice == "6":
            from_acc = input("From Account Number: ")
            to_acc = input("To Account Number: ")
            amount = float(input("Amount to transfer: $"))
            bank.transfer_money(from_acc, to_acc, amount)
        
        elif choice == "7":
            acc_num = input("Account Number: ")
            account = bank.find_account(acc_num)
            if account:
                account.show_details()
            else:
                print("Account not found!")
        
        elif choice == "8":
            acc_num = input("Account Number: ")
            account = bank.find_account(acc_num)
            if account:
                account.show_transactions()
            else:
                print("Account not found!")
        
        elif choice == "9":
            acc_num = input("Account Number: ")
            account = bank.find_account(acc_num)
            if account and isinstance(account, SavingsAccount):
                account.add_interest()
            elif account:
                print("Interest only available for savings accounts!")
            else:
                print("Account not found!")
        
        elif choice == "10":
            principal = float(input("Loan Amount: $"))
            rate = float(input("Interest Rate (%): "))
            months = int(input("Loan Duration (months): "))
            emi = Bank.calculate_loan_emi(principal, rate, months)
            print(f"Monthly EMI: ${emi:.2f}")
            print(f"Total Payment: ${emi * months:.2f}")
        
        elif choice == "11":
            bank.show_all_accounts()
        
        elif choice == "12":
            print("\nThank you for banking with us!")
            break
        
        else:
            print("Invalid choice!")

main()