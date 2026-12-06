+++
title = "GetRaidDuration"
api_version = "101051"
category = "General"
+++

# GetRaidDuration

Returns the current raid duration in milliseconds.

## Signature

```lua
GetRaidDuration()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| raidTime | integer | The current raid duration in milliseconds. |

## Example

```lua
local wasUnderTargetTime = GetRaidDuration() <= GetRaidTargetTime()
