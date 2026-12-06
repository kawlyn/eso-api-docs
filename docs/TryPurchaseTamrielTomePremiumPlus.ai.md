+++
title = "TryPurchaseTamrielTomePremiumPlus"
api_version = "101051"
category = "General"
+++

# TryPurchaseTamrielTomePremiumPlus

Initiates the purchase process for a specific Tamriel Tome.

## Signature

```lua
TryPurchaseTamrielTomePremiumPlus(*integer* _tomeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tomeId | integer | The ID of the tome to purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function OnDialogSetup(dialogData)
    TryPurchaseTamrielTomePremiumPlus(dialogData.tomeId)
end
