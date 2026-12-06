+++
title = "GetAttributeRespecCastTimeRemainingMs"
api_version = "101051"
category = "General"
+++

# GetAttributeRespecCastTimeRemainingMs

Returns the remaining time in milliseconds for an attribute respec cast animation.

## Signature

```lua
GetAttributeRespecCastTimeRemainingMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingMs | integer | The remaining time in milliseconds for the attribute respec cast animation. |

## Example

```lua
local progress = RESPEC_CAST_TIME_MS - GetAttributeRespecCastTimeRemainingMs()
