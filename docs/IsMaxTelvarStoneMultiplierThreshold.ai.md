+++
title = "IsMaxTelvarStoneMultiplierThreshold"
api_version = "101051"
category = "General"
+++

# IsMaxTelvarStoneMultiplierThreshold

Checks if a given Telvar Stone threshold index is at the maximum level.

## Signature

```lua
IsMaxTelvarStoneMultiplierThreshold(luaindex:nilable thresholdIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| thresholdIndex | luaindex:nilable | The index of the Telvar Stone threshold to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAtMaxThreshold | bool | True if the threshold is at the maximum level, otherwise false. |

## Example

```lua
if IsMaxTelvarStoneMultiplierThreshold(thresholdIndex) then
    -- Handle maximum threshold logic
end
