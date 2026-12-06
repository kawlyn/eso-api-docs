+++
title = "CompareItemLinkToCurrentlyEquipped"
api_version = "101051"
category = "General"
+++

# CompareItemLinkToCurrentlyEquipped

Compares an item link to the currently equipped item in a specified slot and returns the derived stat and the difference.

## Signature

```lua
CompareItemLinkToCurrentlyEquipped(*string* _itemLink_, *[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to compare. |
| equipSlot | [EquipSlot|#EquipSlot] | The equipment slot to compare against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| derivedStat | [DerivedStats|#DerivedStats] | The derived stat of the currently equipped item. |
| statDelta | integer | The difference between the item link and the currently equipped item. |

## Example

No examples found in call sites.
