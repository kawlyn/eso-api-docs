+++
title = "IsHouseBankBag"
api_version = "101051"
category = "General"
+++

# IsHouseBankBag

Checks if the provided bag ID corresponds to a house bank bag.

## Signature

```lua
IsHouseBankBag(*[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isHouseBankBag | bool | True if the bag is a house bank bag, false otherwise. |

## Example

```lua
local bankingBag = GetBankingBag()
if IsHouseBankBag(bankingBag) then
    -- Handle house bank logic
end
