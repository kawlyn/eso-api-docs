+++
title = "GetNumSkillAbilities"
api_version = "101051"
category = "General"
+++

# GetNumSkillAbilities

Returns the number of abilities in the specified skill line.

## Signature

```lua
GetNumSkillAbilities(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | `[SkillType|#SkillType]` | The type of skill line. |
| skillLineIndex | `luaindex` | The index of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAbilities | `integer` | The number of abilities in the skill line. |

## Example

```lua
for skillIndex = 1, GetNumSkillAbilities(skillType, skillLineIndex) do
    print("Skill index: " .. skillIndex)
end
