+++
title = "GetClassMasteryCostBySkillLineId"
api_version = "101051"
category = "General"
+++

# GetClassMasteryCostBySkillLineId

Returns the cost required to unlock class mastery for a specific skill line.

## Signature

```lua
GetClassMasteryCostBySkillLineId(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classMasteryCost | integer | The cost required to unlock class mastery for the specified skill line. |

## Example

```lua
local skillLineId = 12345
local masteryCost = GetClassMasteryCostBySkillLineId(skillLineId)
