+++
title = "SetTributePatron"
api_version = "101051"
category = "General"
+++

# SetTributePatron

Sets the tooltip content for a specific Tribute Patron, including details like lore and acquire hints based on provided flags.

## Signature

```lua
SetTributePatron(integer patronId, bool highlightActiveFavorState, bool suppressNotCollectibleWarning, bool showAcquireHint, bool showLore)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the Tribute Patron to display. |
| highlightActiveFavorState | bool | Whether to highlight the active favor state. |
| suppressNotCollectibleWarning | bool | Whether to suppress the warning if the item is not collectible. |
| showAcquireHint | bool | Whether to show the acquire hint. |
| showLore | bool | Whether to show the lore text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetTributePatron(patronData:GetId(), highlightActiveFavorState, suppressNotCollectibleWarning, showAcquireHint, showLore)
