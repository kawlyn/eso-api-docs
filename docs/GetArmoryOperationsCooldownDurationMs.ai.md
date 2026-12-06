+++
title = "GetArmoryOperationsCooldownDurationMs"
api_version = "101051"
category = "General"
+++

# GetArmoryOperationsCooldownDurationMs

Returns the cooldown duration in milliseconds for armory build operations.

## Signature

```lua
GetArmoryOperationsCooldownDurationMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMs | integer | The cooldown duration in milliseconds for armory build operations. |

## Example

```lua
local cooldownMs = GetArmoryOperationsCooldownDurationMs()
local formattedTime = ZO_FormatTimeMilliseconds(cooldownMs, TIME_FORMAT_STYLE_SHOW_LARGEST_UNIT_DESCRIPTIVE, TIME_FORMAT_PRECISION_SECONDS)
print(formattedTime)
