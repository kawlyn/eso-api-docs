+++
title = "GetProgressionSkillCurrentMorphSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetProgressionSkillCurrentMorphSlot

Retrieves the current morph slot for a skill progression ID.

## Signature

```lua
GetProgressionSkillCurrentMorphSlot(*integer* _progressionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progressionId | integer | The progression ID of the skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| morphSlot | [MorphSlot|#MorphSlot] | The current morph slot for the skill. |

## Example

```lua
local currentSlot = GetProgressionSkillCurrentMorphSlot(12345)
