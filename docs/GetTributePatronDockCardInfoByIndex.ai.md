+++
title = "GetTributePatronDockCardInfoByIndex"
api_version = "101051"
category = "General"
+++

# GetTributePatronDockCardInfoByIndex

Retrieves information about a specific card in a patron's dock, including the base card ID, upgrade card ID, and quantity.

## Signature

```lua
GetTributePatronDockCardInfoByIndex(integer patronId, luaindex cardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardIndex | luaindex | The index of the card in the patron's dock. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| baseCardId | integer | The ID of the base card. |
| upgradeCardId | integer | The ID of the upgrade card, or 0 if there is no upgrade. |
| quantity | integer | The quantity of the card. |

## Example

```lua
local baseCardId, upgradeCardId, quantity = GetTributePatronDockCardInfoByIndex(patronId, cardIndex)
