+++
title = "ActionSlotHasStatusEffectFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasStatusEffectFailure

Checks whether the specified action slot has a status effect failure.

## Signature

```lua
ActionSlotHasStatusEffectFailure(luaindex actionSlotIndex, HotBarCategory|#HotBarCategory:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | Index of the action slot to check. |
| hotbarCategory | HotBarCategory|#HotBarCategory:nilable | Hotbar category to check, or nil for the current hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the action slot has a status effect failure, false otherwise. |

## Example

No examples found in call sites.
