+++
title = "ActionSlotHasEffectiveSlotAbilityData"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasEffectiveSlotAbilityData

Checks if the specified action slot has effective slot ability data.

## Signature

```lua
ActionSlotHasEffectiveSlotAbilityData(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar to check, or nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasEffectiveSlotAbilityData | bool | True if the slot has effective slot ability data, false otherwise. |

## Example

```lua
if ActionSlotHasEffectiveSlotAbilityData(1, HOTBAR_CATEGORY_MAIN) then
    self.slots[1] = ZO_SlottableAbility:New(abilityId)
end
