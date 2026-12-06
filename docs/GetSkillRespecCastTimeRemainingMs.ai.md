+++
title = "GetSkillRespecCastTimeRemainingMs"
api_version = "101051"
category = "General"
+++

# GetSkillRespecCastTimeRemainingMs

Returns the remaining time in milliseconds for the current skill respec cast operation.

## Signature

```lua
GetSkillRespecCastTimeRemainingMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingMs | integer | The remaining time in milliseconds for the skill respec cast operation. |

## Example

```lua
local remainingTime = GetSkillRespecCastTimeRemainingMs()
