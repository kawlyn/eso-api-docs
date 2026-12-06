+++
title = "SetTributePatronDockCard"
api_version = "101051"
category = "General"
+++

# SetTributePatronDockCard

Sets the tooltip content for a Tribute Patron Dock card.

## Signature

```lua
SetTributePatronDockCard(integer patronId, luaindex cardIndex, bool showUpgrade)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardIndex | luaindex | The index of the card. |
| showUpgrade | bool | Whether to show upgrade information. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local SHOW_UPGRADE = true
ItemTooltip:SetTributePatronDockCard(data.patronId, data.cardIndex, SHOW_UPGRADE)
