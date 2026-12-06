+++
title = "GetSkillLineUnlockTextById"
api_version = "101051"
category = "General"
+++

# GetSkillLineUnlockTextById

Returns the unlock text for a specific skill line ID.

## Signature

```lua
GetSkillLineUnlockTextById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unlockText | string | The unlock text for the skill line. |

## Example

```lua
local skillLineId = 12345
local unlockText = GetSkillLineUnlockTextById(skillLineId)
print(unlockText)
