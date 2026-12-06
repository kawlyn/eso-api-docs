+++
title = "GetNumSkillLines"
api_version = "101051"
category = "General"
+++

# GetNumSkillLines

Returns the number of skill lines for a specific skill type.

## Signature

```lua
GetNumSkillLines(*[SkillType|#SkillType]* _skillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The skill type to query (e.g., SKILL_TYPE_CLASS). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkillLines | integer | The number of skill lines for the specified skill type. |

## Example

```lua
local numSkillLines = GetNumSkillLines(SKILL_TYPE_CLASS)
for skillLineIndex = 1, numSkillLines do
    -- Process skill line
end
