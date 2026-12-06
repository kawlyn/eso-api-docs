+++
title = "CanChampionSkillTypeBeSlotted"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# CanChampionSkillTypeBeSlotted

Checks whether a specific champion skill type can be slotted into the action bar.

## Signature

```lua
CanChampionSkillTypeBeSlotted(*[ChampionSkillType|#ChampionSkillType]* _championSkillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillType | ChampionSkillType | The champion skill type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSlottable | bool | True if the skill type can be slotted, false otherwise. |

## Example

```lua
if CanChampionSkillTypeBeSlotted(CHAMPION_SKILL_TYPE_POWER) then
    -- Logic to allow slotting
end
