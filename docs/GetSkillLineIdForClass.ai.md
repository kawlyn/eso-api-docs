+++
title = "GetSkillLineIdForClass"
api_version = "101051"
category = "General"
+++

# GetSkillLineIdForClass

Returns the ID of a specific skill line for a given class based on the provided index.

## Signature

```lua
GetSkillLineIdForClass(integer classId, luaindex classSkillLineIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class. |
| classSkillLineIndex | luaindex | The index of the skill line within the class. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Example

```lua
local classId = 1
local numSkillLines = GetNumSkillLinesForClass(classId)
for skillLineIndex = 1, numSkillLines do
    local skillLineId = GetSkillLineIdForClass(classId, skillLineIndex)
    print(skillLineId)
end
