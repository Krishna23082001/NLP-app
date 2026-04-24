import json
import hashlib

class MyDatabase:

    def add_data(self,name,email,password):
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        with open('db.json','r') as rf:
                try:
                    database = json.load(rf)
                except:
                    database = {}

        if email in database:
            return 0
        else:
            database[email]=[name,hashed_password]
            with open('db.json','w') as wf:
                 json.dump(database,wf)
            return 1
    def search(self,email,password):
         hashed_password = hashlib.sha256(password.encode()).hexdigest()
         with open('db.json','r') as rf:
              database = json.load(rf)
              if email in database:
                   if database[email][1]==hashed_password:
                        return 1
                   else:
                        return 0
              else:
                   return 0