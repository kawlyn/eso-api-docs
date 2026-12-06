+++
title = "GetHouseFurnitureCount"
api_version = "101051"
category = "General"
+++

# GetHouseFurnitureCount

Returns the number of furniture items in the specified house.

## Signature

```lua
GetHouseFurnitureCount(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureCount | integer:nilable | The number of furniture items in the house. |

## Example

```lua
local houseId = 12345
local furnitureCount = GetHouseFurnitureCount(houseId)
