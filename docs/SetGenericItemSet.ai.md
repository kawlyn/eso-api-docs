+++
title = "SetGenericItemSet"
api_version = "101051"
category = "General"
+++

# SetGenericItemSet

Sets the generic item set data for the tooltip.

## Signature

```lua
SetGenericItemSet(itemSetId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetGenericItemSet(headerData:GetId())
