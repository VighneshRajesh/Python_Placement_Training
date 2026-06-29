class VISACARD:
    def __init__(self,holder_name, card_number):
        self.holder_name = holder_name
        self.card_number = card_number
        
    def display_details(self):
        print(self.holder_name)
        print(self.card_number)
        
    def compute_rewards(self, amount):
        rewards = amount * 0.01
        print("The rewards for VISA is: ", rewards)
        
class HPVISACARD(VISACARD):
    def __init__(self, holder_name, card_number, purchase_type):
        super().__init__(holder_name, card_number)
        self.purchase_type = purchase_type

    def compute_rewards(self, amount):
        rewards = amount * 0.01
        if self.purchase_type == "Fuel":
            rewards += 10
        print("The rewards for HP VISA is: ", rewards)
#INPUT
card_type=input("Enter VISA/HPVISA:").strip()
amount=float(input("Enter purchase amount:"))
holder_name=input("Enter card holder name:")
card_number=input("Enter card number:")
if card_type not in ["VISA","HPVISA"]:
    print("Invalid card type")
else:
    
    if card_type=="VISA":
        card=VISACARD(holder_name,card_number)
        card.display_details()
        card.compute_rewards(amount)
    else:
        purchase_type=input("Enter purchase type:").strip()
        
        card=HPVISACARD(holder_name,card_number,purchase_type)
        card.display_details()
        card.compute_rewards(amount) 
    
    