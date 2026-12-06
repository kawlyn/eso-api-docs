+++
title = "GetRingOfMaraExperienceBonus"
api_version = "101051"
category = "General"
+++

# GetRingOfMaraExperienceBonus

Returns the experience bonus percentage granted by the Ring of Mara item.

## Signature

```lua
GetRingOfMaraExperienceBonus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bonusPercentage | number | The experience bonus percentage granted by the Ring of Mara. |

## Example

```lua
local bonusPercentage = GetRingOfMaraExperienceBonus() * 100
