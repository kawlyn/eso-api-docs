+++
title = "IsPrimaryHouse"
api_version = "101051"
category = "General"
+++

# IsPrimaryHouse

Determines if a specified house is the player's primary residence.

## Signature

```lua
IsPrimaryHouse(houseId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPrimaryHouse | bool | True if the house is the primary residence, otherwise false. |

## Example

```lua
local isPrimary = IsPrimaryHouse(houseId)
