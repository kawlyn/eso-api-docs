+++
title = "GetTelvarStoneMultiplier"
api_version = "101051"
category = "General"
+++

# GetTelvarStoneMultiplier

Returns the multiplier value for a specific telvar stone threshold.

## Signature

```lua
GetTelvarStoneMultiplier(*luaindex:nilable* _thresholdIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| thresholdIndex | luaindex:nilable | The index of the telvar stone threshold. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| telvarStoneMultiplier | number | The multiplier value for the specified threshold. |

## Example

```lua
local multiplier = GetTelvarStoneMultiplier(thresholdIndex)
