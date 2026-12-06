+++
title = "GetBankingBag"
api_version = "101051"
category = "General"
+++

# GetBankingBag

Returns the bag ID of the currently open bank or storage container.

## Signature

```lua
GetBankingBag()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag | Returns the bag ID of the currently open bank or storage container. |

## Example

```lua
local bankingBag = GetBankingBag()
if bankingBag == BAG_BANK then
    return INVENTORY_BANK
elseif IsFurnitureVault(bankingBag) then
    return INVENTORY_FURNITURE_VAULT
end
