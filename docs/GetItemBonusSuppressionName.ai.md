+++
title = "GetItemBonusSuppressionName"
api_version = "101051"
category = "General"
+++

# GetItemBonusSuppressionName

Returns the localized name of an item bonus suppression type for a given item reference ID.

## Signature

```lua
GetItemBonusSuppressionName([ItemBonusSuppressionType|#ItemBonusSuppressionType] suppressionType, integer refId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| suppressionType | ItemBonusSuppressionType | The type of item bonus suppression. |
| refId | integer | The reference ID of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The localized name of the suppression. |

## Example

```lua
local suppressionName = GetItemBonusSuppressionName(itemBonusSuppressionType, itemBonusSuppressionRefId)
