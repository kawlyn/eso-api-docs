+++
title = "GetNumUpgradesPerStablemasterTraining"
api_version = "101051"
category = "General"
+++

# GetNumUpgradesPerStablemasterTraining

Returns the number of upgrades available for a stablemaster training.

## Signature

```lua
GetNumUpgradesPerStablemasterTraining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUpgrades | integer | The number of upgrades available for a stablemaster training. |

## Example

```lua
local numUpgrades = GetNumUpgradesPerStablemasterTraining()
print("Upgrades available: " .. numUpgrades)
