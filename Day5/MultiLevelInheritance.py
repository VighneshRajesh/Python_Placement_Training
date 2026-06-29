class GrandFather:
    def skill(self):
        print("Reading Current Affairs")
    
class Father(GrandFather):
    def FatherSkill(self):
        
        print("Makes Money")
class Son(Father):
    def SonSkill(self):
        
        print("Eatching reel\n sleeping")
        
#instance of Son

son=Son()
son.SonSkill()
son.FatherSkill()
son.skill()
                   