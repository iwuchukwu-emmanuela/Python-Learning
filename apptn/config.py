import os

class Config:
    DB_HOST = os.getenv("DB_HOST", "my.database.com")
    DB_USERNAME = os.getenv("DB_USERNAME")
    DB_PASSWORD = os.getenv("DB_PASSWORD")








# Something else that you may have also noticed is everything here is uppercase. 
# So generally for environment variables when we're naming them, the naming 
# convention is very similar to variable names, except that everything is 
# uppercase, which indicates again to the reader that these are environment variables.
