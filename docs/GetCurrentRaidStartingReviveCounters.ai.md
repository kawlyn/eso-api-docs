+++
title = "GetCurrentRaidStartingReviveCounters"
api_version = "101051"
category = "General"
+++

# GetCurrentRaidStartingReviveCounters

Returns the total number of revive counters available at the start of a raid encounter.

## Signature

```lua
GetCurrentRaidStartingReviveCounters()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startingReviveCounters | integer:nilable | The maximum number of revives available at the start of the raid. |

## Example

```lua
local maxCount = GetCurrentRaidStartingReviveCounters()
