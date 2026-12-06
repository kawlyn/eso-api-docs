+++
title = "GetEnlightenedMultiplier"
api_version = "101051"
category = "General"
+++

# GetEnlightenedMultiplier

Returns a number used to scale the Enlightened Pool value.

## Signature

```lua
GetEnlightenedMultiplier()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| multiplier | number | The multiplier value used to scale the Enlightened Pool. |

## Example

```lua
local poolValue = GetEnlightenedPool()
local multiplier = GetEnlightenedMultiplier()
local total = poolValue * (multiplier + 1)
