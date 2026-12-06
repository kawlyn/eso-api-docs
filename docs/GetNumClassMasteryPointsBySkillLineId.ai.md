+++
title = "GetNumClassMasteryPointsBySkillLineId"
api_version = "101051"
category = "General"
+++

# GetNumClassMasteryPointsBySkillLineId

Returns the number of class mastery points available for the specified skill line.

## Signature

```lua
GetNumClassMasteryPointsBySkillLineId(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numClassMasteryPoints | integer | The number of class mastery points. |

## Example

```lua
local points = GetNumClassMasteryPointsBySkillLineId(skillLineId)
