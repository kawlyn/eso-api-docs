+++
title = "GetNumCompanionSkillLines"
api_version = "101051"
category = "General"
+++

# GetNumCompanionSkillLines

Returns the number of skill lines for a specific companion skill type.

## Signature

```lua
GetNumCompanionSkillLines(*[SkillType|#SkillType]* _skillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | SkillType|#SkillType | Identifies the specific companion skill type to count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkillLines | integer | Returns the number of skill lines for the specified skill type. |

## Example

```lua
local skillType = SKILLTYPE_WEAPON
for skillLineIndex = 1, GetNumCompanionSkillLines(skillType) do
    -- Logic to process each skill line
end
