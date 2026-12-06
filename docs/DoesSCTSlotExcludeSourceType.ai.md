+++
title = "DoesSCTSlotExcludeSourceType"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# DoesSCTSlotExcludeSourceType

Checks whether a specific slot excludes a specific target type for SCT.

## Signature

```lua
DoesSCTSlotExcludeSourceType(luaindex slotIndex, [SCTUnitType|#SCTUnitType] targetType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | luaindex | The slot index to check. |
| targetType | [SCTUnitType|#SCTUnitType] | The target type to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allowed | bool | True if the slot excludes the target type, false otherwise. |

## Example

No examples found in call sites.
