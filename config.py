from pydantic_settings import BaseSettings,SettingsConfigDict


config=SettingsConfigDict(env_file=".env",
                                    env_ignore_empty=True,
                                    extra="ignore",
                                    ) 

class database_settings(BaseSettings):  #By inheriting from BaseSettings, this class isn't just a regular Python class. Pydantic takes over the initialization. When you create an instance of this class, it will automatically look for environment variables or key-value pairs in a .env file that match the field names defined inside it.

# below are the feild names
    postgress_server:str
    postgress_user:str
    postgress_password:str
    postgress_port:int
    postgress_DB:str

    model_config=config
#    
    #This tells Pydantic how and where to look for the settings
    @property
    def database_url(self):
        return f"postgresql+asyncpg://{self.postgress_user}:{self.postgress_password}@{self.postgress_server}:{self.postgress_port}/{self.postgress_DB}" #This is a standard Python property. Once Pydantic successfully loads and validates all the fields, you can access this dynamically generated string.


settings=database_settings()#The moment this line runs: 1. Pydantic looks into your OS environment variables and your .env file.  2. It parses the values and checks their types. 3. It instantiates the settings object

class admin_settings(BaseSettings):

    model_config=config
    SECRET_KEY:str
    HEADER_ALGO:str

admin_settings=admin_settings()


class redis_settings(BaseSettings):

    model_config=config
    REDIS_HOST:str
    REDIS_PORT:int
    
redis_settings = redis_settings()