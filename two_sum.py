from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List

app = FastAPI(
    title="Two Sum API",
    description="REST API to solve Two Sum problem using O(n) HashMap approach",
    version="1.0.0"
)

class TwoSumRequest(BaseModel):
    nums: List[int] = Field(
        ...,
        json_schema_extra={"example": [2, 7, 11, 15]}
    )
    target: int = Field(
        ...,
        json_schema_extra={"example": 9}
    )

class TwoSumResponse(BaseModel):
    indices: List[int] = Field(
        ...,
        json_schema_extra={"example": [0, 1]}
    )

@app.post("/two-sum", response_model=TwoSumResponse)
def two_sum(request: TwoSumRequest):
    nums = request.nums
    target = request.target

    lookup = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in lookup:
            return TwoSumResponse(indices=[lookup[complement], i])
        lookup[num] = i

    raise HTTPException(status_code=400, detail="No valid two sum solution found")
