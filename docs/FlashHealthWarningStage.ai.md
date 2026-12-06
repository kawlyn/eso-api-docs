+++
title = "FlashHealthWarningStage"
api_version = "101051"
category = "General"
+++

# FlashHealthWarningStage

Triggers a visual flash of the health bar based on the specified warning stage for the given duration in milliseconds.

## Signature

```lua
FlashHealthWarningStage(*[HealthWarningStage|#HealthWarningStage]* _stage_, *integer* _flashTimeMs_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| stage | [HealthWarningStage|#HealthWarningStage] | The health warning stage to flash. |
| flashTimeMs | integer | The duration of the flash in milliseconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local warningStage = GetWarningStage(healthPercent)
FlashHealthWarningStage(warningStage, 1000)
