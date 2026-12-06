+++
title = "GetTelvarStoneThresholdAmount"
api_version = "101051"
category = "General"
+++

# GetTelvarStoneThresholdAmount

Retrieves the minimum amount of Telvar Stones required to reach a specific threshold index.

## Signature

```lua
GetTelvarStoneThresholdAmount(luaindex:nilable thresholdIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| thresholdIndex | luaindex:nilable | The index of the Telvar Stone threshold to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minimumAmount | integer | The minimum amount of Telvar Stones required to reach the specified threshold. |

## Example

```lua
local currentThresholdAmount = GetTelvarStoneThresholdAmount(0)
