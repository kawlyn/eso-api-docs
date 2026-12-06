+++
title = "SetTributeCard"
api_version = "101051"
category = "General"
+++

# SetTributeCard

Sets the tribute card data on a tooltip control.

## Signature

```lua
SetTributeCard(integer patronId, integer cardId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardId | integer | The ID of the card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetTributeCard(12345, 67890)
