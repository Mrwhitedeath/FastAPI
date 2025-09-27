from fastapi import FastAPI

app = FastAPI()


@app.get("/", tags=["Hello"])
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}", tags=["Hello"])
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

@app.post("/")
async def fist_app():
pass

#jwdjkl;wjdlwk