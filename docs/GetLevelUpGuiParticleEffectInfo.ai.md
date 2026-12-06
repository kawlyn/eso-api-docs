+++
title = "GetLevelUpGuiParticleEffectInfo"
api_version = "101051"
category = "General"
+++

# GetLevelUpGuiParticleEffectInfo

Retrieves particle effect configuration data for a specific level and index.

## Signature

```lua
GetLevelUpGuiParticleEffectInfo(*integer* _level_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the particle effect. |
| index | luaindex | The index of the particle effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | textureName | The texture file name for the particle. |
| normalizedVelocityMin | number | The minimum normalized velocity of the particle. |
| normalizedVelocityMax | number | The maximum normalized velocity of the particle. |
| durationMinS | number | The minimum duration of the particle in seconds. |
| durationMaxS | number | The maximum duration of the particle in seconds. |
| particlesPerSecond | integer | The number of particles spawned per second. |
| startScaleMin | number | The minimum starting scale of the particle. |
| startScaleMax | number | The maximum starting scale of the particle. |
| endScaleMin | number | The minimum ending scale of the particle. |
| endScaleMax | number | The maximum ending scale of the particle. |
| startAlpha | number | The starting alpha transparency of the particle. |
| endAlpha | number | The ending alpha transparency of the particle. |
| r | number | The red color component of the particle. |
| g | number | The green color component of the particle. |
| b | number | The blue color component of the particle. |
| normalizedStartPoint1X | number | The normalized X coordinate of the first start point. |
| normalizedStartPoint1Y | number | The normalized Y coordinate of the first start point. |
| normalizedStartPoint2X | number | The normalized X coordinate of the second start point. |
| normalizedStartPoint2Y | number | The normalized Y coordinate of the second start point. |
| angleRadians | number | The rotation angle of the particle in radians. |

## Example

```lua
local maskWidth, maskHeight = self.maskControl:GetDimensions()
for i = 1, numParticleEffects do
    local texture, normalizedVelocityMin, normalizedVelocityMax, durationMinS, durationMaxS, particlesPerSecond, startScaleMin, startScaleMax, endScaleMin, endScaleMax, startAlpha,
        endAlpha, r, g, b, normalizedStartPoint1X, normalizedStartPoint1Y, normalizedStartPoint2X, normalizedStartPoint2Y, angleRadians = GetLevelUpGuiParticleEffectInfo(level, i)

    local startPoint1X = normalizedStartPoint1X * maskWidth
    local startPoint1Y = normalizedStartPoint1Y * maskHeight
    local startPoint2X = normalizedStartPoint2X * maskWidth
end
