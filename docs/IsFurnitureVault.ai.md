+++
title = "IsFurnitureVault"
api_version = "101051"
category = "General"
+++

# IsFurnitureVault

Checks if the specified bag ID corresponds to the furniture vault.

## Signature

```lua
IsFurnitureVault(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFurnitureVault | bool | True if the bag is the furniture vault, false otherwise. |

## Example

```lua
local bagId = BAG_BACKPACK
if IsFurnitureVault(bagId) then
    print("This is the furniture vault.")
end
