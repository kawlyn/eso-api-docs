+++
title = "GetNumSkillLinesForClass"
api_version = "101051"
category = "General"
+++

# GetNumSkillLinesForClass

Returns the number of skill lines associated with a specific class ID.

## Signature

```lua
GetNumSkillLinesForClass(*integer* _classId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkillLines | integer | The number of skill lines for the specified class. |

## Example

```lua
local numSkillLines = GetNumSkillLinesForClass(classId)
