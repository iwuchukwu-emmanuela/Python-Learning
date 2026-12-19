from fastapi import FastAPI
from apptn.route.user import create_user_router
from apptn.exception_handlers import add_exception_handlers

def create_application() -> FastAPI:
    router = create_user_router()

    app = FastAPI()
    app.include_router(router)
    add_exception_handlers(app)
  
    
    return app

app = create_application()





      
     








# *And I've already refreshed, but going in here, we can see now the post method is added here. So we have the get before which essentially reads data, retrieves data. But now we have the posting here, which is essentially sort of a creation*.
# *So where we're sending data and it's going to create for us* . 

# Response Models. Expanded Field Information. # Path Parameter
# Request Bodies. # Put and Delete. # Docstring. # Async Function
