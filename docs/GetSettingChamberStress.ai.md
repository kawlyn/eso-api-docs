+++
title = "GetSettingChamberStress"
api_version = "101051"
category = "General"
+++

# GetSettingChamberStress

Returns the stress value for the current setting chamber in the lockpicking minigame.

## Signature

```lua
GetSettingChamberStress()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stress | number | The stress value of the current setting chamber. |

## Example

```lua
local chamberIndex = 1
local stress = GetSettingChamberStress()
UpdateChamber(chamberIndex, stress)
