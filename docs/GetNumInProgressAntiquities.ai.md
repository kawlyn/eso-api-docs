+++
title = "GetNumInProgressAntiquities"
api_version = "101051"
category = "General"
+++

# GetNumInProgressAntiquities

Returns the number of antiquities currently in progress.

## Signature

```lua
GetNumInProgressAntiquities()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numInProgressAntiquities | integer | The number of in-progress antiquities. |

## Example

```lua
local numInProgressAntiquities = GetNumInProgressAntiquities()
for antiquityIndex = 1, numInProgressAntiquities do
    if GetInProgressAntiquityId(antiquityIndex) then
        -- Logic to process in-progress antiquity
    end
end
