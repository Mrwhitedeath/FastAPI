from fastapi import FastAPI

app = FastAPI()


@app.get("/", tags=["Hello"])
async def root():
    return {"message": "Hello Everybody"}


@app.get("/hello/{name}", tags=["Hello"])
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
