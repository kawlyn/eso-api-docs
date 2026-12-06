+++
title = "GetRaidReviveCountersRemaining"
api_version = "101051"
category = "General"
+++

# GetRaidReviveCountersRemaining

Returns the number of remaining raid revive counters for the current player or group.

## Signature

```lua
GetRaidReviveCountersRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentCounter | integer:nilable | The number of remaining raid revive counters. |

## Example

```lua
local remaining = GetRaidReviveCountersRemaining() or 0
