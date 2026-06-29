class GrandFather:
    def GrandFatherSkills(self):
        print("Reading Skills.")

class Father(GrandFather):
    def FatherSkills(self):
        print("Makes Money.")
class Son(Father):
    def SonSkills(self):
        print("1. Watching Reels\n2. Sleeping\n3. Playing Games\n4.Studying")
        
son= Son()
son.SonSkills()
son.FatherSkills()
son.GrandFatherSkills()        
 