+++
title = "ActionSlotHasRequirementFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasRequirementFailure

Checks whether a specific action slot has a requirement failure based on the provided slot index and optional hotbar category.

## Signature

```lua
ActionSlotHasRequirementFailure(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar to check. If nil, checks the default hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a requirement failure, false otherwise. |

## Example

No examples found in call sites.
