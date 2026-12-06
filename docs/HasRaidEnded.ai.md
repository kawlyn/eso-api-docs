+++
title = "HasRaidEnded"
api_version = "101051"
category = "General"
+++

# HasRaidEnded

Determines whether a raid has ended.

## Signature

```lua
HasRaidEnded()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ended | bool | True if the raid has ended, false otherwise. |

## Example

```lua
local applicable = IsPlayerInReviveCounterRaid() and (IsRaidInProgress() or HasRaidEnded())
