+++
title = "GetTelvarStoneMultiplierThresholdIndex"
api_version = "101051"
category = "General"
+++

# GetTelvarStoneMultiplierThresholdIndex

Returns the index of the current Telvar Stone multiplier threshold.

## Signature

```lua
GetTelvarStoneMultiplierThresholdIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| thresholdIndex | luaindex:nilable | The index of the current Telvar Stone multiplier threshold. |

## Example

```lua
self.telvarStoneThreshold = GetTelvarStoneMultiplierThresholdIndex()
