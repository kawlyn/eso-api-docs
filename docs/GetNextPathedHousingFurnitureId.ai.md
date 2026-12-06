+++
title = "GetNextPathedHousingFurnitureId"
api_version = "101051"
category = "General"
+++

# GetNextPathedHousingFurnitureId

Returns the next pathed housing furniture ID in the list.

## Signature

```lua
GetNextPathedHousingFurnitureId(id64:nilable lastFurnitureId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastFurnitureId | id64:nilable | The last pathed furniture ID to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextFurnitureId | id64:nilable | The next pathed furniture ID in the list, or nil if there is no next item. |

## Example

```lua
local lastFurnitureId = 123456789
local nextFurnitureId = GetNextPathedHousingFurnitureId(lastFurnitureId)
if nextFurnitureId then
    print("Next pathed furniture ID:", nextFurnitureId)
end
