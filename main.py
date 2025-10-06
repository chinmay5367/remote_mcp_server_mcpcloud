import random
from fastmcp import FastMCP

#create mcp server instance
mcp=FastMCP(name="Remote Demo Server")

@mcp.tool
def get_random(min_val:int=1,max_val:int=100) -> int:
    "Get random numbers between 1 and 100"
    return random.randint(min_val,max_val) 

@mcp.tool
def add_2(a:float, b:float) ->float:
    "add 2 float and return an float"
    return a+b 

if __name__=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)