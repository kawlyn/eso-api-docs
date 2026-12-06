+++
title = "GetAbilityIdForHotbarSlotAtIndex"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetAbilityIdForHotbarSlotAtIndex

Returns the ability ID for the specified slot on the specified hotbar category for the given role index.

## Signature

```lua
GetAbilityIdForHotbarSlotAtIndex(*luaindex* _roleIndex_, *[HotBarCategory|#HotBarCategory]* _hotbar_, *luaindex* _slot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roleIndex | luaindex | The role index to query. |
| hotbar | [HotBarCategory|#HotBarCategory] | The hotbar category to query. |
| slot | luaindex | The slot index to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID associated with the slot, or 0 if the slot is empty. |

## Example

```lua
local abilityId = GetAbilityIdForHotbarSlotAtIndex(1, HOTBAR_CATEGORY_MAIN, 1)
