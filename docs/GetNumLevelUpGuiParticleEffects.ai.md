+++
title = "GetNumLevelUpGuiParticleEffects"
api_version = "101051"
category = "General"
+++

# GetNumLevelUpGuiParticleEffects

Returns the number of particle effects associated with the specified level.

## Signature

```lua
GetNumLevelUpGuiParticleEffects(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for particle effects. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numEffects | integer | The number of particle effects for the specified level. |

## Example

```lua
local level = 50
local numParticleEffects = GetNumLevelUpGuiParticleEffects(level)
print("Number of effects: " .. numParticleEffects)
