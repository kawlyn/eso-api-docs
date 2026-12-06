+++
title = "GetRaidTargetTime"
api_version = "101051"
category = "General"
+++

# GetRaidTargetTime

Returns the target time limit for a raid trial.

## Signature

```lua
GetRaidTargetTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| raidTargetTime | integer | The target time limit for the raid in milliseconds. |

## Example

```lua
local wasUnderTargetTime = GetRaidDuration() <= GetRaidTargetTime()
