+++
title = "GetSelectedDiggingActiveSkill"
api_version = "101051"
category = "General"
+++

# GetSelectedDiggingActiveSkill

Returns the currently selected digging active skill.

## Signature

```lua
GetSelectedDiggingActiveSkill()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| diggingActiveSkill | DiggingActiveSkills (nilable) | The currently selected digging active skill, or nil if none is selected. |

## Example

```lua
local selectedSkill = GetSelectedDiggingActiveSkill()
if selectedSkill then
    UseDiggingActiveSkillOnSelectedCell(selectedSkill)
end
