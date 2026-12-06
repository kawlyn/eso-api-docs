+++
title = "GetNumHouseTemplatesForHouse"
api_version = "101051"
category = "General"
+++

# GetNumHouseTemplatesForHouse

Returns the number of house templates associated with a specific house ID.

## Signature

```lua
GetNumHouseTemplatesForHouse(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHouseTemplates | integer | The number of house templates for the specified house ID. |

## Example

```lua
local houseId = GetCurrentZoneHouseId()
local count = GetNumHouseTemplatesForHouse(houseId)
for index = 1, count do
    local houseTemplateId = GetHouseTemplateIdByIndexForHouse(houseId, index)
    -- Process house template
end
