+++
title = "GetItemTraitSuppressionInfo"
api_version = "101051"
category = "General"
+++

# GetItemTraitSuppressionInfo

Returns information about whether a specific item trait is suppressed and the type of suppression applied.

## Signature

```lua
*GetItemTraitSuppressionInfo(*[ItemTraitType|#ItemTraitType]* _itemTraitType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitType | ItemTraitType | The trait type to check for suppression. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suppressionType | ItemBonusSuppressionType | The type of suppression applied to the trait. |
| refId | integer | The reference ID associated with the suppression. |

## Example

```lua
local itemBonusSuppressionType, itemBonusSuppressionRefId = GetItemTraitSuppressionInfo(traitType)
