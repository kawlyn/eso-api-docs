+++
title = "GetPlayerStat"
api_version = "101051"
category = "General"
+++

# GetPlayerStat

Retrieves the current value of a derived stat for the player based on the specified bonus option.

## Signature

```lua
GetPlayerStat([DerivedStats|#DerivedStats] derivedStat, [StatBonusOption|#StatBonusOption] statBonusOption)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| derivedStat | DerivedStats | The specific derived stat to query. |
| statBonusOption | StatBonusOption | Determines how to handle stat bonuses. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | integer | The current value of the derived stat. |

## Example

```lua
local currentHealth = GetPlayerStat(DERIVEDSTAT_HEALTH)
