+++
title = "SetTributePatronStarterCard"
api_version = "101051"
category = "General"
+++

# SetTributePatronStarterCard

Sets tooltip information for a tribute patron starter card.

## Signature

```lua
SetTributePatronStarterCard(integer patronId, luaindex cardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardIndex | luaindex | The index of the card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetTributePatronStarterCard(data.patronId, data.cardIndex)
