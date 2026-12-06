+++
title = "GetHouseTemplateIdByIndexForHouse"
api_version = "101051"
category = "General"
+++

# GetHouseTemplateIdByIndexForHouse

Returns the ID of the house template at the specified index for the given house.

## Signature

```lua
GetHouseTemplateIdByIndexForHouse(integer houseId, luaindex houseTemplateIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| houseTemplateIndex | luaindex | The index of the house template to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the house template at the specified index. |

## Example

```lua
local houseId = 12345
for index = 1, GetNumHouseTemplatesForHouse(houseId) do
    local houseTemplateId = GetHouseTemplateIdByIndexForHouse(houseId, index)
    -- Use houseTemplateId
end
