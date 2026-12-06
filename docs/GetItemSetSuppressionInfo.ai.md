+++
title = "GetItemSetSuppressionInfo"
api_version = "101051"
category = "General"
+++

# GetItemSetSuppressionInfo

Retrieves the suppression type and reference ID for an item set's bonuses.

## Signature

```lua
GetItemSetSuppressionInfo(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suppressionType | [ItemBonusSuppressionType|#ItemBonusSuppressionType] | The type of suppression applied to the item set. |
| refId | integer | The reference ID of the item causing the suppression. |

## Example

```lua
local suppressionType, refId = GetItemSetSuppressionInfo(setId)
