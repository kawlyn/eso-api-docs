+++
title = "GetSkillProgressionIdForHotbarSlotOverrideRule"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSkillProgressionIdForHotbarSlotOverrideRule

Returns the skill progression ID for a specific action slot and hotbar category override rule.

## Signature

```lua
GetSkillProgressionIdForHotbarSlotOverrideRule(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory] hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The skill progression ID associated with the slot and category. |

## Example

```lua
local progressionId = GetSkillProgressionIdForHotbarSlotOverrideRule(actionSlotIndex, hotbarCategory)
if progressionId ~= 0 then
    self.overrideSlotSkillDatas[actionSlotIndex] = SKILLS_DATA_MANAGER:GetSkillDataByProgressionId(progressionId)
end
