+++
title = "GetDefaultHouseTemplateIdForHouse"
api_version = "101051"
category = "General"
+++

# GetDefaultHouseTemplateIdForHouse

Retrieves the ID of the default house template for a specific house.

## Signature

```lua
GetDefaultHouseTemplateIdForHouse(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the default house template. |

## Example

```lua
local defaultHouseTemplateId = GetDefaultHouseTemplateIdForHouse(houseId)
