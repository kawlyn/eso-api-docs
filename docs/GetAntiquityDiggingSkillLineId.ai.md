+++
title = "GetAntiquityDiggingSkillLineId"
api_version = "101051"
category = "General"
+++

# GetAntiquityDiggingSkillLineId

Returns the integer ID of the skill line associated with antiquity digging.

## Signature

```lua
GetAntiquityDiggingSkillLineId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| diggingSkillLineId | integer | The integer ID of the skill line associated with antiquity digging. |

## Example

```lua
local diggingSkillLineId = GetAntiquityDiggingSkillLineId()
if skillLineId == diggingSkillLineId then
    -- Handle digging skill line logic
end
