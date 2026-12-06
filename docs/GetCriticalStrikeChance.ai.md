+++
title = "GetCriticalStrikeChance"
api_version = "101051"
category = "General"
+++

# GetCriticalStrikeChance

Converts a raw critical strike stat value into a percentage chance.

## Signature

```lua
GetCriticalStrikeChance(number _statValue_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| statValue | number | The raw stat value to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chance | number | The calculated percentage chance. |

## Example

```lua
local value = 100
local percent = GetCriticalStrikeChance(value)
print(percent)
